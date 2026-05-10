#pragma once
#include "AbstractScreen.h"
#include "Button.h"
#include "RendererUtils.h"
#include "Game.h"
#include "AssetManager.h"
#include <memory>
#include <vector>

class MyScreen : public AbstractScreen {
public:
    void init() override;
    void update(float dt) override;
    void render() override;
    void handleEvent(const SDL_Event& event) override;
    void cleanup() override;

private:
    SDL_Texture* img_0 = nullptr;
    std::unique_ptr<Button> btn_4;
    std::unique_ptr<Button> btn_5;
};
