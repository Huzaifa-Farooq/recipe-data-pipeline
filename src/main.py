import os
import json
import polars as pl

from ingestion.load_recipes import load_recipes_from_json
from extraction.extract_recipes import extract_all
from transformation.transformation import transform


BASE_DATA_DIR = r"D:\recipe-data-pipeline\data"
RAW_DIR = os.path.join(BASE_DATA_DIR, "raw")
STAGING_DIR = os.path.join(BASE_DATA_DIR, "staging")
PROCESSED_DIR = os.path.join(BASE_DATA_DIR, "processed")

# create required directories
for dir in [STAGING_DIR, PROCESSED_DIR]:
    os.makedirs(dir, exist_ok=True)

# 1. Ingestion
recipes = load_recipes_from_json(RAW_DIR)
print(f"Total recipes loaded: {len(recipes)}")

# 2. Extraction - extract relevant fields as separate key, object attributes
extracted_data = {}
for recipe in recipes:
    recipe_id, recipe_obj = extract_all(recipe)
    keys = recipe_obj.keys()
    if not extracted_data:
        # initialize extracted_data with keys and empty lists
        extracted_data = {key: [] for key in keys}
    for key in keys:
        extracted_data[key].append({
            "recipe_id": recipe_id,
            "data": recipe_obj[key]
        })

# 3. Staging - save extracted data to staging directory
staging_dfs = {
    key: pl.DataFrame(value)
    for key, value in extracted_data.items()
}
for column, column_data in staging_dfs.items():
    column_data.write_parquet(os.path.join(STAGING_DIR, f"{column}.parquet"))

# 4. Transformation - apply transformations to the staged data
transformed_dfs = {}
for column, column_data in staging_dfs.items():
    transformed_dfs[column] = transform(column, column_data)


