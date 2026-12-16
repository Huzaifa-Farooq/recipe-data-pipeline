def extract_recipe(recipe):
    return {
        "recipe_id": recipe.get("Recipe ID"),
        "title": recipe.get("Recipe Title"),
        "country": recipe.get("Country"),
        "cuisine_raw": recipe.get("Cuisine"),
        "servings_raw": recipe.get("Servings"),
        "calories_total": recipe.get("Calories (KCal)"),
        "protein_g_total": recipe.get("Protein (g)"),
        "fat_g_total": recipe.get("Fat (g)"),
        "carbs_g_total": recipe.get("Carbohydrates (g)"),
        "cooking_time": recipe.get("Cooking Time"),
        "preparation_time": recipe.get("Preparation Time"),
        "dietary_style": recipe.get("Dietary Style"),
        "source": recipe.get("Source"),
        "recipedb_url": recipe.get("Recipe URL"),
        "primary_image": recipe.get("PrimaryImage"),
        "other_images": recipe.get("OtherImages"),
        "filename": recipe.get("filename"),
    }


def extract_ingredients(recipe):
    return recipe.get("ingredients", recipe.get("ingridients", []))

def extract_nutrition(recipe):
    return recipe.get("nutritional_profile", [])


def extract_instructions(recipe):
    return recipe.get("instructions", [])


def extract_temporal_process(recipe):
    return recipe.get("temporal_process", [])


def extract_utensils(recipe):
    return recipe.get("utensils_used", [])


def extract_rating(recipe):
    rating = recipe.get("rating", {})
    return {
        "overall": rating.get("overall"),
        "count": rating.get("count"),
        "str": rating.get("str")
    }

def extract_all(recipe):
    obj = {
        "recipe": extract_recipe(recipe),
        "ingredients": extract_ingredients(recipe),
        "nutrition": extract_nutrition(recipe),
        "instructions": extract_instructions(recipe),
        "temporal_process": extract_temporal_process(recipe),
        "utensils": extract_utensils(recipe),
        "ratings": extract_rating(recipe)
    }
    # ensure recipe_id is present in all extracted objects
    recipe_id = obj["recipe"].get("recipe_id")
    if recipe_id is None:
        raise ValueError("Recipe ID is missing in the recipe data.")

    return (recipe_id, obj)
