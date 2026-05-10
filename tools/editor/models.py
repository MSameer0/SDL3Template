import json

class ScreenElement:
    def __init__(self, type, x, y, w, h, properties=None):
        self.type = type
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.properties = properties or {}

    def to_dict(self):
        return {
            "type": self.type,
            "x": self.x,
            "y": self.y,
            "w": self.w,
            "h": self.h,
            "properties": self.properties
        }

class ScreenProject:
    def __init__(self, name):
        self.name = name
        self.elements = []

    def add_element(self, element):
        self.elements.append(element)

    def save(self, path):
        data = {
            "name": self.name,
            "elements": [e.to_dict() for e in self.elements]
        }
        with open(path, 'w') as f:
            json.dump(data, f, indent=4)

    @staticmethod
    def load(path):
        with open(path, 'r') as f:
            data = json.load(f)
        project = ScreenProject(data["name"])
        for e_data in data["elements"]:
            project.add_element(ScreenElement(
                e_data["type"], e_data["x"], e_data["y"], e_data["w"], e_data["h"], e_data["properties"]
            ))
        return project
