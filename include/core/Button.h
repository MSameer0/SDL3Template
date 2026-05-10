#pragma once
#include <SDL3/SDL.h>
#include <string>
#include <functional>
#include "RendererUtils.h"
#include "AssetManager.h"

enum class ClickMode {
    ON_PRESS,
    ON_RELEASE
};

enum class AnimPreset {
    NONE,
    PUNCH,  // Simple scale down
    SPRING  // Satisfying bounce
};

class Button {
public:
    Button(float x, float y, float w, float h, const std::string& text);

    void setOnClick(std::function<void()> callback) { onClick = callback; }
    void setClickMode(ClickMode mode) { clickMode = mode; }
    void setPosition(float nx, float ny) { x = nx; y = ny; }
    void setSize(float nw, float nh) { w = nw; h = nh; }
    void setColors(SDL_Color normal, SDL_Color hover, SDL_Color press);
    void setAnimPreset(AnimPreset preset) { animPreset = preset; }

    void handleEvent(const SDL_Event& event);
    void update(float dt);
    void render(SDL_Renderer* renderer);

private:
    float x, y, w, h;
    float currentScale = 1.0f;
    float targetScale = 1.0f;
    float velocity = 0.0f;
    std::string text;
    bool hovered = false;
    bool pressed = false;
    
    ClickMode clickMode = ClickMode::ON_RELEASE;
    AnimPreset animPreset = AnimPreset::SPRING;
    std::function<void()> onClick;

    SDL_Color normalColor = { 100, 100, 100, 255 };
    SDL_Color hoverColor = { 130, 130, 130, 255 };
    SDL_Color pressColor = { 80, 80, 80, 255 };
};
