import pandera.polars as pa
from pandera import Check


class IngredientSchema(pa.DataFrameModel):
    recipe_id: int = pa.Field(ge=1)
    ingredient_name: str
    quantity: float = pa.Field(ge=0, nullable=True)
    unit: str = pa.Field(nullable=True)
    state: str = pa.Field(nullable=True)
    energy_kcal: float = pa.Field(ge=0, nullable=True)
    carbs_g: float = pa.Field(ge=0, nullable=True)
    protein_g: float = pa.Field(ge=0, nullable=True)
    fat_g: float = pa.Field(ge=0, nullable=True)


class InstructionsSchema(pa.DataFrameModel):
    recipe_id: int = pa.Field(ge=1)
    step_no: int = pa.Field(ge=1)
    text: str


class NutritionSchema(pa.DataFrameModel):
    recipe_id: int = pa.Field(ge=1)
    nutrien: str
    quantity: float = pa.Field(ge=0, nullable=True)


class RatingSchema(pa.DataFrameModel):
    recipe_id: int = pa.Field(ge=1)
    total_ratings: int = pa.Field(ge=0, nullable=True)
    average: int = pa.Field(ge=0, le=5, nullable=True)
    rating_str: str = pa.Field(nullable=True)


class RecipeSchema(pa.DataFrameModel):
    recipe_id: int = pa.Field(ge=1)
    recipe_name: str
    country: str
    cuisine: str
    region: str
    continent: str
    dietary_style: str
    source: str
    recipedb_url: str
    primary_image: str = pa.Field(nullable=True)
    other_images: list[str] = pa.Field(nullable=True)
    filename: str = pa.Field(nullable=False)
    calories_total: float = pa.Field(ge=0, nullable=True)
    protein_g_total: float = pa.Field(ge=0, nullable=True)
    fat_g_total: float = pa.Field(ge=0, nullable=True)
    carbs_g_total: float = pa.Field(ge=0, nullable=True)
    preparation_time_minutes: int = pa.Field(ge=0, nullable=True)
    cooking_time_minutes: int = pa.Field(ge=0, nullable=True)
    serving_quantity_min: int = pa.Field(ge=0, nullable=True)
    serving_quantity_max: int = pa.Field(ge=0, nullable=True)
    serving_unit: str = pa.Field(nullable=True)


class TemporalProcessSchema(pa.DataFrameModel):
    recipe_id: int = pa.Field(ge=1)
    step_no: int = pa.Field(ge=1)
    stage: str
    description: str


class UtensilSchema(pa.DataFrameModel):
    recipe_id: int = pa.Field(ge=1)
    utensil_name: str
