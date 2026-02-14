import ast
import os
import json

class RepoMapper:
    def __init__(self, target_path):
        self.target_path = target_path

    def get_skeleton(self):
        skeleton = {}
        for root, _, files in os.walk(self.target_path):
            for file in files:
                if file.endswith(".py"):
                    full_path = os.path.join(root, file)
                    with open(full_path, "r") as f:
                        try:
                            tree = ast.parse(f.read())
                            skeleton[full_path] = {
                                "functions": [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)],
                                "classes": [n.name for n in ast.walk(tree) if isinstance(n, ast.ClassDef)],
                                "file_size": os.path.getsize(full_path)
                            }
                        except SyntaxError:
                            print(f"Skipping {file} due to syntax error.")
        return skeleton

# Test it out!
file_path = r"/Users/georgeagie/School/safety-classifier"
if __name__ == "__main__":
    mapper = RepoMapper(file_path)
    print(json.dumps(mapper.get_skeleton(), indent=2))