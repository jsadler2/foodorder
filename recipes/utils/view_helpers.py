from collections import defaultdict


def aggregate_ingredients(selected_recipes, weekly_frequencies):
    ingredient_totals = defaultdict(float)

    for recipe in selected_recipes:
        multiplier = weekly_frequencies.get(str(recipe.id), 1) * 4  # 4 weeks per month
        for ri in recipe.ingredients.all():
            ingredient = ri.ingredient
            unit = ri.unit
            base_qty = ri.quantity * multiplier  # * ingredient.conversion_to_base

            # Key by ingredient + unit (so all "Salt, teaspoon" entries combine)
            key = (ingredient, unit if unit else None)
            ingredient_totals[key] += base_qty

    return ingredient_totals
