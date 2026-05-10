#include "Game.h"
#include <SDL3_image/SDL_image.h>
#include <SDL3_ttf/SDL_ttf.h>
#include "AssetManager.h"
#include <iostream>

Game& Game::getInstance() {
    static Game instance;
    return instance;
}

bool Game::init() {
    if (SDL_Init(SDL_INIT_VIDEO | SDL_INIT_EVENTS) < 0) {
        return false;
    }

    if (TTF_Init() < 0) {
        return false;
    }

    // Window creation: 1280x720, no resizing/maximizing as requested
    window = SDL_CreateWindow("SDL3 Template", 1280, 720, 0);
    if (!window) return false;

    renderer = SDL_CreateRenderer(window, NULL);
    if (!renderer) return false;

    // Set virtual resolution to 1080p (1920x1080)
    SDL_SetRenderLogicalPresentation(renderer, 1920, 1080, SDL_LOGICAL_PRESENTATION_LETTERBOX);

    return true;
}

void Game::run() {
    uint64_t lastTime = SDL_GetTicks();

    while (running) {
        uint64_t currentTime = SDL_GetTicks();
        float dt = (currentTime - lastTime) / 1000.0f;
        lastTime = currentTime;

        handleEvents();
        update(dt);
        render();
    }
}

void Game::handleEvents() {
    SDL_Event event;
    while (SDL_PollEvent(&event)) {
        // Map mouse/touch events to our 1080p virtual space
        SDL_ConvertEventToRenderCoordinates(renderer, &event);

        if (event.type == SDL_EVENT_QUIT) {
            running = false;
        }

        if (event.type == SDL_EVENT_KEY_DOWN) {
            if (event.key.key == SDLK_F11) {
                isFullscreen = !isFullscreen;
                SDL_SetWindowFullscreen(window, isFullscreen);
            }
        }

        if (currentScreen) {
            currentScreen->handleEvent(event);
        }
    }
}

void Game::update(float dt) {
    if (currentScreen) {
        currentScreen->update(dt);
    }
}

void Game::render() {
    SDL_SetRenderDrawColor(renderer, 0, 0, 0, 255);
    SDL_RenderClear(renderer);

    if (currentScreen) {
        currentScreen->render();
    }

    SDL_RenderPresent(renderer);
}

void Game::setScreen(std::unique_ptr<AbstractScreen> newScreen) {
    if (currentScreen) {
        currentScreen->cleanup();
    }
    currentScreen = std::move(newScreen);
    if (currentScreen) {
        currentScreen->init();
    }
}

void Game::cleanup() {
    AssetManager::getInstance().clear();
    if (renderer) SDL_DestroyRenderer(renderer);
    if (window) SDL_DestroyWindow(window);
    TTF_Quit();
    SDL_Quit();
}
