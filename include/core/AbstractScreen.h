#pragma once
#include <SDL3/SDL.h>

class AbstractScreen {
public:
    virtual ~AbstractScreen() = default;

    virtual void init() = 0;
    virtual void update(float dt) = 0;
    virtual void render() = 0;
    virtual void handleEvent(const SDL_Event& event) = 0;
    virtual void cleanup() = 0;
};
