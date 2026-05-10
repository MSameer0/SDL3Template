import os
import shutil

class Exporter:
    def __init__(self, project_root):
        self.project_root = project_root
        self.include_dir = os.path.join(project_root, "include", "screens")
        self.src_dir = os.path.join(project_root, "src", "screens")
        self.assets_dir = os.path.join(project_root, "assets")

    def format_float(self, val):
        return f"{float(val):.1f}f"

    def export(self, screen_project):
        name = screen_project.name
        safe_name = name.replace(" ", "")
        
        # 1. Create Directories
        os.makedirs(self.include_dir, exist_ok=True)
        os.makedirs(self.src_dir, exist_ok=True)
        screen_assets_dir = os.path.join(self.assets_dir, "menus", safe_name.lower())
        os.makedirs(screen_assets_dir, exist_ok=True)
        fonts_dir = os.path.join(self.assets_dir, "fonts")
        os.makedirs(fonts_dir, exist_ok=True)

        # 2. Process Assets and build code
        init_code = []
        render_code = []
        handle_event_code = []
        members = []
        includes = ['#include "AbstractScreen.h"', '#include "Button.h"', '#include "RendererUtils.h"', '#include "Game.h"', '#include "AssetManager.h"']

        for i, el in enumerate(screen_project.elements):
            x = self.format_float(el.x)
            y = self.format_float(el.y)
            w = self.format_float(el.w)
            h = self.format_float(el.h)

            if el.type == "Button":
                var_name = f"btn_{i}"
                members.append(f"    std::unique_ptr<Button> {var_name};")
                init_code.append(f"    {var_name} = std::make_unique<Button>({x}, {y}, {w}, {h}, \"{el.properties.get('text', 'Button')}\");")
                
                # Colors
                c_norm = el.properties.get('color_normal', [100, 100, 100, 255])
                c_hov = el.properties.get('color_hover', [130, 130, 130, 255])
                c_pres = el.properties.get('color_press', [80, 80, 80, 255])
                init_code.append(f"    {var_name}->setColors({{ {c_norm[0]}, {c_norm[1]}, {c_norm[2]}, {c_norm[3]} }}, {{ {c_hov[0]}, {c_hov[1]}, {c_hov[2]}, {c_hov[3]} }}, {{ {c_pres[0]}, {c_pres[1]}, {c_pres[2]}, {c_pres[3]} }});")
                
                # Animation Preset
                preset = el.properties.get('anim_preset', 'SPRING').upper()
                init_code.append(f"    {var_name}->setAnimPreset(AnimPreset::{preset});")

                handle_event_code.append(f"    {var_name}->handleEvent(event);")
                render_code.append(f"    {var_name}->render(Game::getInstance().getRenderer());")
            
            elif el.type == "Image":
                src_path = el.properties.get("path")
                if src_path and os.path.exists(src_path):
                    filename = os.path.basename(src_path)
                    dest_path = os.path.join(screen_assets_dir, filename)
                    shutil.copy2(src_path, dest_path)
                    
                    rel_path = f"assets/menus/{safe_name.lower()}/{filename}"
                    var_name = f"img_{i}"
                    members.append(f"    SDL_Texture* {var_name} = nullptr;")
                    init_code.append(f"    {var_name} = AssetManager::getInstance().loadTexture(Game::getInstance().getRenderer(), \"{rel_path}\");")
                    render_code.append(f"    if ({var_name}) {{ SDL_FRect r = {{ {x}, {y}, {w}, {h} }}; SDL_RenderTexture(Game::getInstance().getRenderer(), {var_name}, nullptr, &r); }}")

            elif el.type == "Text":
                text = el.properties.get("text", "")
                font_path = el.properties.get("font_path")
                font_size = el.properties.get("font_size", 24)
                color = el.properties.get("color", [255, 255, 255, 255])
                
                rel_font_path = "assets/fonts/default.ttf"
                if font_path and os.path.exists(font_path):
                    font_filename = os.path.basename(font_path)
                    dest_font = os.path.join(fonts_dir, font_filename)
                    if not os.path.exists(dest_font):
                        shutil.copy2(font_path, dest_font)
                    rel_font_path = f"assets/fonts/{font_filename}"

                render_code.append(f"    {{")
                render_code.append(f"        TTF_Font* f = AssetManager::getInstance().loadFont(\"{rel_font_path}\", {font_size});")
                render_code.append(f"        RendererUtils::drawText(Game::getInstance().getRenderer(), f, \"{text}\", {x}, {y}, {{ {color[0]}, {color[1]}, {color[2]}, {color[3]} }});")
                render_code.append(f"    }}")

            elif el.type == "Rect":
                color = el.properties.get("color", [255, 255, 255, 255])
                filled = str(el.properties.get("filled", True)).lower()
                render_code.append(f"    RendererUtils::drawRect(Game::getInstance().getRenderer(), {x}, {y}, {w}, {h}, {{ {color[0]}, {color[1]}, {color[2]}, {color[3]} }}, {filled});")

        # 3. Generate Header
        h_content = f"""#pragma once
{"\n".join(includes)}
#include <memory>
#include <vector>

class {safe_name} : public AbstractScreen {{
public:
    void init() override;
    void update(float dt) override;
    void render() override;
    void handleEvent(const SDL_Event& event) override;
    void cleanup() override;

private:
{"\n".join(members)}
}};
"""
        with open(os.path.join(self.include_dir, f"{safe_name}.h"), "w") as f:
            f.write(h_content)

        # 4. Generate CPP
        cpp_content = f"""#include "{safe_name}.h"

void {safe_name}::init() {{
{"\n".join(init_code)}
}}

void {safe_name}::update(float dt) {{
"""
        for m in members:
            if "unique_ptr<Button>" in m:
                var = m.split()[-1].replace(";", "")
                cpp_content += f"    {var}->update(dt);\n"
        
        cpp_content += f"""}}

void {safe_name}::render() {{
{"\n".join(render_code)}
}}

void {safe_name}::handleEvent(const SDL_Event& event) {{
{"\n".join(handle_event_code)}
}}

void {safe_name}::cleanup() {{
}}
"""
        with open(os.path.join(self.src_dir, f"{safe_name}.cpp"), "w") as f:
            f.write(cpp_content)

        print(f"Exported {safe_name} successfully.")
