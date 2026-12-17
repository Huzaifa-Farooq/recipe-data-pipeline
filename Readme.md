# Recipe Data Pipeline

A Python ETL pipeline for recipe data gathered from [RecipeDB](https://cosylab.iiitd.edu.in/recipedb/). It turns nested JSON records into typed, validated Parquet datasets for recipes and their related data.

## Stages

The orchestration in [src/main.py](src/main.py) runs each stage in sequence:

- **Ingestion** — reads JSON files from `data/raw/`.
- **Extraction** — separates recipe fields and nested ingredients, nutrition, instructions, temporal processes, utensils, and ratings while carrying `recipe_id` across datasets.
- **Staging** — writes the extracted records as Parquet under `data/staging/`, using defined Polars schemas for the nested input structures.
- **Transformation** — reshapes and normalizes the extracted data into analysis-friendly columns and rows.
- **Validation** — checks data quality, Pandera schemas, and relationships back to the recipe dataset.
- **Loading** — writes the validated datasets as Parquet under `data/processed/`.

## Tools and techniques

- **Python** coordinates the pipeline and handles JSON input.
- **Polars** provides typed DataFrames and writes the Parquet datasets.
- **Pandera** validates transformed Polars DataFrames against dataset schemas.
- **Regular expressions and string parsing** extract structured values from cuisine paths, serving ranges, cooking times, instructions, and ratings.
- **Quality and relationship checks** catch duplicate recipe IDs, missing recipe names, blank ingredient/utensil names, schema violations, and recipe IDs not present in the recipe dataset.

The transformed outputs cover `recipe`, `ingredients`, `nutrition`, `instructions`, `temporal_process`, `utensils`, and `ratings`.


The imports in [src/main.py](src/main.py) expect the `src` directory to be on Python's import path.
