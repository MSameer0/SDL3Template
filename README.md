# SDL3 Project Template & Screen Editor

A professional-grade SDL3 template featuring a virtual 1080p renderer, a modular screen management system, and a dedicated Python-based visual screen editor.

## Features

- **SDL3 Core**: Pre-configured with SDL3, SDL3_image, and SDL3_ttf using CMake FetchContent.
- **Virtual Resolution**: 1920x1080 logical resolution mapped to a 1280x720 window (Letterboxed).
- **Fullscreen**: Press `F11` to toggle fullscreen.
- **Screen System**: Extend `AbstractScreen` to create new game states or menus.
- **UI Button**: Built-in `Button` class with press animations and configurable click/release actions.
- **Asset Management**: Automatic asset synchronization between the editor and the C++ project.

## Directory Structure

- `include/core`: Core engine headers (Game, Screen, UI).
- `src/core`: Engine implementation.
- `src/screens` & `include/screens`: Location for exported screens from the editor.
- `assets/`: Textures and fonts (automatically copied to the build directory).
- `tools/editor`: The Python-based Screen Editor.

## Getting Started

### 1. Requirements
- CMake 3.20+
- C++ 20 Compiler (GCC, Clang, or MSVC)
- Python 3.x (for the editor)

### 2. Building the Project
```bash
mkdir build
cd build
cmake ..
cmake --build .
```
The `assets` folder is automatically copied to the executable's root folder during the build process.

### 3. Using the Screen Editor
Navigate to `tools/editor` and run:
```bash
python main.py
```
- **Add Elements**: Buttons, Images, Text, and Rectangles.
- **Properties**: Modify position, size, and content in the right sidebar (press Enter to apply changes).
- **Export**: Click `Export C++` to generate the `.h` and `.cpp` files directly into the project and sync assets.

## Screen Lifecycle
Each screen implements:
- `init()`: Called once when the screen is set.
- `update(float dt)`: Frame update logic.
- `render()`: Drawing logic (1080p space).
- `handleEvent(const SDL_Event& event)`: Input handling.
- `cleanup()`: Resource release.

## Contributing
This template is designed to be easily extensible. Feel free to add more UI components to `include/core` and update the `Exporter` in the editor to support them!
