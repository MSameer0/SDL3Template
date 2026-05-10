#include "MyScreen.h"

void MyScreen::init() {
    img_0 = AssetManager::getInstance().loadTexture(Game::getInstance().getRenderer(), "assets/menus/myscreen/image.png");
    btn_4 = std::make_unique<Button>(436.0f, 438.0f, 200.0f, 50.0f, "Button");
    btn_4->setColors({ 100, 100, 100, 255 }, { 130, 130, 130, 255 }, { 80, 80, 80, 255 });
    btn_4->setAnimPreset(AnimPreset::SPRING);
    btn_5 = std::make_unique<Button>(1026.0f, 438.0f, 200.0f, 50.0f, "Button");
    btn_5->setColors({ 100, 100, 100, 255 }, { 130, 130, 130, 255 }, { 80, 80, 80, 255 });
    btn_5->setAnimPreset(AnimPreset::PUNCH);
}

void MyScreen::update(float dt) {
    btn_4->update(dt);
    btn_5->update(dt);
}

void MyScreen::render() {
    if (img_0) { SDL_FRect r = { 810.0f, 146.0f, 200.0f, 200.0f }; SDL_RenderTexture(Game::getInstance().getRenderer(), img_0, nullptr, &r); }
    {
        TTF_Font* f = AssetManager::getInstance().loadFont("assets/fonts/falcon-sport-two-italic.ttf", 24);
        RendererUtils::drawText(Game::getInstance().getRenderer(), f, "Sample Text", 264.0f, 190.0f, { 125, 227, 207, 255 });
    }
    RendererUtils::drawRect(Game::getInstance().getRenderer(), 196.0f, 600.0f, 200.0f, 50.0f, { 141, 211, 159, 255 }, true);
    RendererUtils::drawRect(Game::getInstance().getRenderer(), 770.0f, 618.0f, 200.0f, 50.0f, { 255, 255, 255, 255 }, false);
    btn_4->render(Game::getInstance().getRenderer());
    btn_5->render(Game::getInstance().getRenderer());
}

void MyScreen::handleEvent(const SDL_Event& event) {
    btn_4->handleEvent(event);
    btn_5->handleEvent(event);
}

void MyScreen::cleanup() {
}
