import os
import json


def load_recipes_from_json(folder_path):
    all_recipes = []
    for filename in os.listdir(folder_path)[:10]:
        if filename.endswith(".json"):
            filepath = os.path.join(folder_path, filename)
            with open(filepath, "r", encoding="utf-8") as f:
                try:
                    recipes = json.load(f)
                    print(f"Loaded {len(recipes)} recipes from JSON.")
                    # use only 10 for development
                    all_recipes.extend(recipes[:10])
                except json.JSONDecodeError as e:
                    print(f"Error reading {filename}: {e}")

    return all_recipes
