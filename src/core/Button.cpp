#include "Button.h"

Button::Button(float x, float y, float w, float h, const std::string& text)
    : x(x), y(y), w(w), h(h), text(text) {}

void Button::setColors(SDL_Color normal, SDL_Color hover, SDL_Color press) {
    normalColor = normal;
    hoverColor = hover;
    pressColor = press;
}

void Button::handleEvent(const SDL_Event& event) {
    float mx = -1, my = -1;
    bool eventCaptured = false;

    if (event.type == SDL_EVENT_MOUSE_MOTION) {
        mx = event.motion.x;
        my = event.motion.y;
        eventCaptured = true;
    } else if (event.type == SDL_EVENT_MOUSE_BUTTON_DOWN || event.type == SDL_EVENT_MOUSE_BUTTON_UP) {
        mx = event.button.x;
        my = event.button.y;
        eventCaptured = true;
    }

    if (eventCaptured) {
        hovered = (mx >= x && mx <= x + w && my >= y && my <= y + h);
    }

    if (event.type == SDL_EVENT_MOUSE_BUTTON_DOWN) {
        if (hovered && event.button.button == SDL_BUTTON_LEFT) {
            pressed = true;
            if (animPreset != AnimPreset::NONE) targetScale = 0.9f;
            if (clickMode == ClickMode::ON_PRESS && onClick) onClick();
        }
    } else if (event.type == SDL_EVENT_MOUSE_BUTTON_UP) {
        if (pressed && hovered && event.button.button == SDL_BUTTON_LEFT) {
            if (clickMode == ClickMode::ON_RELEASE && onClick) onClick();
        }
        pressed = false;
        targetScale = 1.0f;
    }
}

void Button::update(float dt) {
    if (animPreset == AnimPreset::SPRING) {
        float spring = 400.0f;
        float damping = 25.0f;
        float force = spring * (targetScale - currentScale);
        velocity += force * dt;
        velocity -= damping * velocity * dt;
        currentScale += velocity * dt;
    } else if (animPreset == AnimPreset::PUNCH) {
        currentScale += (targetScale - currentScale) * 20.0f * dt;
    } else {
        currentScale = 1.0f;
    }
}

void Button::render(SDL_Renderer* renderer) {
    SDL_Color color = normalColor;
    if (pressed) color = pressColor;
    else if (hovered) color = hoverColor;

    float drawW = w * currentScale;
    float drawH = h * currentScale;
    float drawX = x + (w - drawW) / 2.0f;
    float drawY = y + (h - drawH) / 2.0f;

    RendererUtils::drawRect(renderer, drawX, drawY, drawW, drawH, color);
    
    TTF_Font* font = AssetManager::getInstance().loadFont("assets/fonts/default.ttf", 24);
    int tw = 0, th = 0;
    if (font) {
        TTF_GetStringSize(font, text.c_str(), 0, &tw, &th);
    } else {
        tw = text.length() * 24;
        th = 24;
    }
    
    float tx = drawX + (drawW - tw) / 2.0f;
    float ty = drawY + (drawH - th) / 2.0f;
    RendererUtils::drawText(renderer, font, text, tx, ty, {255, 255, 255, 255});
}
