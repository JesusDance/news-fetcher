import json
from pathlib import Path


class JsonHandle:
    def __init__(self, data: dict, path: Path):
        if not isinstance(data, dict):
            raise ValueError("Data must be a dictionary")
        self.data = data
        if not isinstance(path, Path):
            raise ValueError("path must be a Path obj")
        self.path = path


    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.data, fp=f, ensure_ascii=False, indent=4)


    def load(self):
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                news = json.load(f)
                title_id = 0
                try:
                    for article in news["articles"]:
                        title_id += 1
                        print(f"{title_id}: {article['title']}")
                except KeyError:
                    print("There's no key with names articles or title")
        except FileNotFoundError:
            print("File not found")
