import json

class JSONStorage:

    def __init__(self, filename):
        self.filename = filename

    def load(self) -> list[dict]:
        try:
            with open(self.filename, "r", encoding="UTF-8") as file:
                return json.load(file)
        except FileNotFoundError:
            return []

    def save(self, data):
        try:
            with open(self.filename, "w", encoding="UTF-8") as file:
                json.dump(data, file, indent=10)
        except FileNotFoundError:
            return []
