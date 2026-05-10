#pragma once
#include "AbstractScreen.h"
#include "Button.h"
#include <memory>
#include <vector>

class ExampleScreen : public AbstractScreen {
public:
    void init() override;
    void update(float dt) override;
    void render() override;
    void handleEvent(const SDL_Event& event) override;
    void cleanup() override;

private:
    std::unique_ptr<Button> btnOnClick;
    std::unique_ptr<Button> btnOnRelease;
    float time = 0.0f;
};
