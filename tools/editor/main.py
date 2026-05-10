import tkinter as tk
from tkinter import filedialog, colorchooser, messagebox, ttk
from models import ScreenProject, ScreenElement
from exporter import Exporter
import os

class ScreenEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("SDL3 Screen Editor")
        self.project = ScreenProject("NewScreen")
        self.selected_element = None
        self.drag_data = {"x": 0, "y": 0, "item": None}

        self.setup_ui()

    def setup_ui(self):
        # Toolbar
        toolbar = tk.Frame(self.root, bd=1, relief=tk.RAISED)
        toolbar.pack(side=tk.TOP, fill=tk.X)

        tk.Button(toolbar, text="Save Project", command=self.save_project).pack(side=tk.LEFT, padx=2, pady=2)
        tk.Button(toolbar, text="Load Project", command=self.load_project).pack(side=tk.LEFT, padx=2, pady=2)
        tk.Button(toolbar, text="Export C++", command=self.export_cpp).pack(side=tk.LEFT, padx=2, pady=2)

        # Main Area
        main_frame = tk.Frame(self.root)
        main_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        # Toolbox
        toolbox = tk.Frame(main_frame, width=150, bd=1, relief=tk.SUNKEN)
        toolbox.pack(side=tk.LEFT, fill=tk.Y)
        tk.Label(toolbox, text="Tools", font=('Arial', 10, 'bold')).pack(pady=5)
        
        tools = [
            ("Add Button", "Button"),
            ("Add Image", "Image"),
            ("Add Text", "Text"),
            ("Add Rect", "Rect")
        ]
        for label, el_type in tools:
            tk.Button(toolbox, text=label, command=lambda t=el_type: self.add_element(t)).pack(fill=tk.X, padx=5, pady=2)

        # Canvas (1920x1080 scaled down)
        self.canvas_scale = 0.5
        self.canvas = tk.Canvas(main_frame, width=1920*self.canvas_scale, height=1080*self.canvas_scale, bg="#1a1a1a")
        self.canvas.pack(side=tk.LEFT, padx=10, pady=10)
        self.canvas.bind("<Button-1>", self.on_canvas_click)
        self.canvas.bind("<B1-Motion>", self.on_canvas_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_canvas_release)

        # Property Editor
        self.prop_frame = tk.Frame(main_frame, width=250, bd=1, relief=tk.SUNKEN)
        self.prop_frame.pack(side=tk.RIGHT, fill=tk.Y)
        tk.Label(self.prop_frame, text="Properties", font=('Arial', 10, 'bold')).pack(pady=5)
        
        self.prop_canvas = tk.Canvas(self.prop_frame)
        self.prop_scrollbar = ttk.Scrollbar(self.prop_frame, orient="vertical", command=self.prop_canvas.yview)
        self.prop_list = tk.Frame(self.prop_canvas)
        
        self.prop_list.bind("<Configure>", lambda e: self.prop_canvas.configure(scrollregion=self.prop_canvas.bbox("all")))
        self.prop_canvas.create_window((0, 0), window=self.prop_list, anchor="nw")
        self.prop_canvas.configure(yscrollcommand=self.prop_scrollbar.set)
        
        self.prop_canvas.pack(side="left", fill="both", expand=True)
        self.prop_scrollbar.pack(side="right", fill="y")

    def add_element(self, el_type):
        el = ScreenElement(el_type, 100, 100, 200, 50)
        if el_type == "Text":
            el.properties["text"] = "Sample Text"
            el.properties["font_size"] = 24
        elif el_type == "Button":
            el.properties["text"] = "Button"
            el.properties["anim_preset"] = "SPRING"
            el.properties["color_normal"] = [100, 100, 100, 255]
            el.properties["color_hover"] = [130, 130, 130, 255]
            el.properties["color_press"] = [80, 80, 80, 255]
        elif el_type == "Rect":
            el.properties["color"] = [255, 255, 255, 255]
            el.properties["filled"] = True
        elif el_type == "Image":
            path = filedialog.askopenfilename(title="Select Image", filetypes=[("Images", "*.png *.jpg *.jpeg")])
            if path:
                el.properties["path"] = path
                el.w, el.h = 200, 200
            else: return

        self.project.add_element(el)
        self.refresh_canvas()

    def refresh_canvas(self):
        self.canvas.delete("all")
        # Draw logical bounds
        self.canvas.create_rectangle(0, 0, 1920*self.canvas_scale, 1080*self.canvas_scale, outline="#333")
        
        for i, el in enumerate(self.project.elements):
            x1, y1 = el.x * self.canvas_scale, el.y * self.canvas_scale
            x2, y2 = (el.x + el.w) * self.canvas_scale, (el.y + el.h) * self.canvas_scale
            
            is_sel = (el == self.selected_element)
            outline_color = "cyan" if is_sel else "white"

            if el.type == "Button":
                c = el.properties.get("color_normal", [100, 100, 100])
                hex_c = '#{:02x}{:02x}{:02x}'.format(c[0], c[1], c[2])
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=hex_c, outline=outline_color, tags=f"el_{i}")
                self.canvas.create_text((x1+x2)/2, (y1+y2)/2, text=el.properties.get("text", ""), fill="white", tags=f"el_{i}")
            elif el.type == "Image":
                self.canvas.create_rectangle(x1, y1, x2, y2, outline="green", tags=f"el_{i}")
                self.canvas.create_text((x1+x2)/2, (y1+y2)/2, text="IMAGE", fill="green", tags=f"el_{i}")
            elif el.type == "Text":
                c = el.properties.get("color", [255, 255, 255])
                hex_c = '#{:02x}{:02x}{:02x}'.format(c[0], c[1], c[2])
                self.canvas.create_text(x1, y1, text=el.properties.get("text", ""), fill=hex_c, anchor=tk.NW, tags=f"el_{i}")
            elif el.type == "Rect":
                c = el.properties.get("color", [255, 255, 255])
                hex_c = '#{:02x}{:02x}{:02x}'.format(c[0], c[1], c[2])
                fill = hex_c if el.properties.get("filled", True) else ""
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=fill, outline=hex_c if not fill else outline_color, tags=f"el_{i}")

    def on_canvas_click(self, event):
        items = self.canvas.find_overlapping(event.x, event.y, event.x, event.y)
        if items:
            tags = self.canvas.gettags(items[-1])
            for tag in tags:
                if tag.startswith("el_"):
                    idx = int(tag.split("_")[1])
                    self.selected_element = self.project.elements[idx]
                    self.drag_data = {"item": idx, "x": event.x, "y": event.y}
                    self.show_properties()
                    self.refresh_canvas()
                    return
        self.selected_element = None
        self.show_properties()
        self.refresh_canvas()

    def on_canvas_drag(self, event):
        if self.selected_element:
            dx = (event.x - self.drag_data["x"]) / self.canvas_scale
            dy = (event.y - self.drag_data["y"]) / self.canvas_scale
            self.selected_element.x += dx
            self.selected_element.y += dy
            self.drag_data["x"] = event.x
            self.drag_data["y"] = event.y
            self.refresh_canvas()

    def on_canvas_release(self, event):
        self.drag_data["item"] = None

    def show_properties(self):
        for widget in self.prop_list.winfo_children():
            widget.destroy()
        
        # Global Properties (Screen Name)
        tk.Label(self.prop_list, text="Screen Properties", font=('Arial', 9, 'bold')).pack(pady=(0, 5))
        self.add_prop_entry("Screen Name", self.project.name, lambda v: setattr(self.project, 'name', v))
        tk.Frame(self.prop_list, height=2, bd=1, relief=tk.SUNKEN).pack(fill=tk.X, pady=10)

        if not self.selected_element: return
        el = self.selected_element
        tk.Label(self.prop_list, text="Element Properties", font=('Arial', 9, 'bold')).pack(pady=(0, 5))
        
        # Common
        self.add_prop_entry("Name", el.properties.get("name", el.type), lambda v: el.properties.update({"name": v}))
        self.add_prop_entry("X", el.x, lambda v: setattr(el, 'x', float(v)))
        self.add_prop_entry("Y", el.y, lambda v: setattr(el, 'y', float(v)))
        self.add_prop_entry("W", el.w, lambda v: setattr(el, 'w', float(v)))
        self.add_prop_entry("H", el.h, lambda v: setattr(el, 'h', float(v)))

        # Specific
        if el.type in ["Button", "Text"]:
            self.add_prop_entry("Text", el.properties.get("text", ""), lambda v: el.properties.update({"text": v}))
        
        if el.type == "Text":
            self.add_prop_entry("Size", el.properties.get("font_size", 24), lambda v: el.properties.update({"font_size": int(v)}))
            tk.Button(self.prop_list, text="Change Font", command=self.pick_font).pack(fill=tk.X, pady=5)
            tk.Button(self.prop_list, text="Text Color", command=lambda: self.pick_color("color")).pack(fill=tk.X)

        if el.type == "Button":
            tk.Label(self.prop_list, text="Animation Preset").pack(pady=(10, 0))
            preset_var = tk.StringVar(value=el.properties.get("anim_preset", "SPRING"))
            presets = ["NONE", "PUNCH", "SPRING"]
            cb = ttk.Combobox(self.prop_list, textvariable=preset_var, values=presets)
            cb.pack(fill=tk.X)
            cb.bind("<<ComboboxSelected>>", lambda e: el.properties.update({"anim_preset": preset_var.get()}))

            tk.Button(self.prop_list, text="Normal Color", command=lambda: self.pick_color("color_normal")).pack(fill=tk.X, pady=(10, 0))
            tk.Button(self.prop_list, text="Hover Color", command=lambda: self.pick_color("color_hover")).pack(fill=tk.X)
            tk.Button(self.prop_list, text="Press Color", command=lambda: self.pick_color("color_press")).pack(fill=tk.X)

        if el.type == "Rect":
            fill_var = tk.BooleanVar(value=el.properties.get("filled", True))
            tk.Checkbutton(self.prop_list, text="Filled", variable=fill_var, command=lambda: [el.properties.update({"filled": fill_var.get()}), self.refresh_canvas()]).pack()
            tk.Button(self.prop_list, text="Rect Color", command=lambda: self.pick_color("color")).pack(fill=tk.X)

    def add_prop_entry(self, label, value, callback):
        frame = tk.Frame(self.prop_list)
        frame.pack(fill=tk.X, pady=2)
        tk.Label(frame, text=label, width=8, anchor="w").pack(side=tk.LEFT)
        ent = tk.Entry(frame)
        ent.insert(0, str(value))
        ent.pack(side=tk.LEFT, fill=tk.X, expand=True)
        ent.bind("<Return>", lambda e: [callback(ent.get()), self.refresh_canvas()])

    def pick_color(self, prop_key):
        color = colorchooser.askcolor()[0]
        if color:
            self.selected_element.properties[prop_key] = [int(color[0]), int(color[1]), int(color[2]), 255]
            self.refresh_canvas()

    def pick_font(self):
        path = filedialog.askopenfilename(title="Select Font", filetypes=[("Fonts", "*.ttf")])
        if path:
            self.selected_element.properties["font_path"] = path

    def save_project(self):
        path = filedialog.asksaveasfilename(defaultextension=".screen", filetypes=[("Screen Project", "*.screen")])
        if path:
            self.project.name = os.path.basename(path).replace(".screen", "")
            self.project.save(path)

    def load_project(self):
        path = filedialog.askopenfilename(filetypes=[("Screen Project", "*.screen")])
        if path:
            self.project = ScreenProject.load(path)
            self.refresh_canvas()

    def export_cpp(self):
        root_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        exporter = Exporter(root_path)
        exporter.export(self.project)
        messagebox.showinfo("Export", f"Screen {self.project.name} exported successfully!")

if __name__ == "__main__":
    root = tk.Tk()
    app = ScreenEditor(root)
    root.mainloop()
