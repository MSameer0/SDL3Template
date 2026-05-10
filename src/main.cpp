#include "Game.h"
#include "ExampleScreen.h"
#include "MyScreen.h"

int main(int argc, char* argv[]) {
    Game& game = Game::getInstance();
    if (game.init()) {
        game.setScreen(std::make_unique<MyScreen>());
        game.run();
    }
    game.cleanup();
    return 0;
}
