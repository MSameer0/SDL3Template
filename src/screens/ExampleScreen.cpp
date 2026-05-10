#include "ExampleScreen.h"
#include "Game.h"
#include "RendererUtils.h"
#include <iostream>
#include <cmath>

void ExampleScreen::init() {
    std::cout << "Initializing Example Screen..." << std::endl;
    
    btnOnClick = std::make_unique<Button>(1920/2 - 250, 600, 200, 60, "On Click");
    btnOnClick->setClickMode(ClickMode::ON_PRESS);
    btnOnClick->setOnClick([]() {
        std::cout << ">>> ACTION: Button Pressed (ON_PRESS) <<<" << std::endl;
    });

    btnOnRelease = std::make_unique<Button>(1920/2 + 50, 600, 200, 60, "On Release");
    btnOnRelease->setClickMode(ClickMode::ON_RELEASE);
    btnOnRelease->setOnClick([]() {
        std::cout << ">>> ACTION: Button Released (ON_RELEASE) <<<" << std::endl;
    });
}

void ExampleScreen::update(float dt) {
    btnOnClick->update(dt);
    btnOnRelease->update(dt);
}

void ExampleScreen::render() {
    SDL_Renderer* renderer = Game::getInstance().getRenderer();
    
    // Clear with a dark background
    SDL_SetRenderDrawColor(renderer, 15, 15, 20, 255);
    SDL_RenderClear(renderer);

    // Title rendering with Fallback
    TTF_Font* font = AssetManager::getInstance().loadFont("assets/fonts/default.ttf", 72);
    
    // Center logic
    int tw, th;
    std::string title = "SDL3 TEMPLATE";
    if (font) {
        TTF_GetStringSize(font, title.c_str(), 0, &tw, &th);
    } else {
        tw = title.length() * 24; // Debug font approx width at 3x scale
        th = 24;
    }

    RendererUtils::drawText(renderer, font, title, 1920/2 - tw/2, 300, {255, 255, 255, 255});

    btnOnClick->render(renderer);
    btnOnRelease->render(renderer);
}

void ExampleScreen::handleEvent(const SDL_Event& event) {
    btnOnClick->handleEvent(event);
    btnOnRelease->handleEvent(event);
}

void ExampleScreen::cleanup() {
}
