#pragma once
#include <SDL3/SDL.h>
#include <memory>
#include "AbstractScreen.h"

class Game {
public:
    static Game& getInstance();

    bool init();
    void run();
    void cleanup();

    void setScreen(std::unique_ptr<AbstractScreen> newScreen);
    SDL_Renderer* getRenderer() const { return renderer; }

private:
    Game() = default;
    
    SDL_Window* window = nullptr;
    SDL_Renderer* renderer = nullptr;
    std::unique_ptr<AbstractScreen> currentScreen = nullptr;
    bool running = true;
    bool isFullscreen = false;

    void handleEvents();
    void update(float dt);
    void render();
};
