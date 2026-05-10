#pragma once
#include <SDL3/SDL.h>
#include <SDL3_image/SDL_image.h>
#include <SDL3_ttf/SDL_ttf.h>
#include <string>
#include <unordered_map>

class AssetManager {
public:
    static AssetManager& getInstance();

    SDL_Texture* loadTexture(SDL_Renderer* renderer, const std::string& path);
    TTF_Font* loadFont(const std::string& path, int size);
    
    void clear();

private:
    AssetManager() = default;
    ~AssetManager();

    std::unordered_map<std::string, SDL_Texture*> textures;
    std::unordered_map<std::string, TTF_Font*> fonts;
};
