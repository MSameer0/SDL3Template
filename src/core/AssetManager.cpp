#include "AssetManager.h"
#include <iostream>

AssetManager& AssetManager::getInstance() {
    static AssetManager instance;
    return instance;
}

AssetManager::~AssetManager() {
    clear();
}

SDL_Texture* AssetManager::loadTexture(SDL_Renderer* renderer, const std::string& path) {
    if (textures.find(path) != textures.end()) {
        return textures[path];
    }

    // Check if file exists first
    SDL_PathInfo info;
    if (!SDL_GetPathInfo(path.c_str(), &info)) {
        std::cerr << "AssetManager Error: File not found: " << path << " (Path might be incorrect)" << std::endl;
        return nullptr;
    }

    // Load as surface first for better compatibility
    SDL_Surface* surface = IMG_Load(path.c_str());
    if (!surface) {
        std::cerr << "AssetManager Error: IMG_Load failed for: " << path << " Error: " << SDL_GetError() << std::endl;
        return nullptr;
    }

    SDL_Texture* texture = SDL_CreateTextureFromSurface(renderer, surface);
    SDL_DestroySurface(surface); // Surface no longer needed

    if (!texture) {
        std::cerr << "AssetManager Error: Failed to create texture from surface: " << path << " Error: " << SDL_GetError() << std::endl;
        return nullptr;
    }

    textures[path] = texture;
    return texture;
}

TTF_Font* AssetManager::loadFont(const std::string& path, int size) {
    std::string key = path + "_" + std::to_string(size);
    if (fonts.find(key) != fonts.end()) {
        return fonts[key];
    }

    TTF_Font* font = TTF_OpenFont(path.c_str(), (float)size);
    if (!font) {
        static std::string lastFailedPath = "";
        if (lastFailedPath != path) {
            std::cerr << "AssetManager Error: Could not load font at '" << path << "'. Make sure the file exists in the assets/fonts folder!" << std::endl;
            lastFailedPath = path;
        }
        return nullptr;
    }

    fonts[key] = font;
    return font;
}

void AssetManager::clear() {
    for (auto& pair : textures) {
        SDL_DestroyTexture(pair.second);
    }
    textures.clear();

    for (auto& pair : fonts) {
        TTF_CloseFont(pair.second);
    }
    fonts.clear();
}
