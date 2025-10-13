from collections import defaultdict

def aggregate_ingredients(selected_recipes, weekly_frequencies):
    ingredient_totals = defaultdict(float)

    for recipe in selected_recipes:
        multiplier = weekly_frequencies.get(str(recipe.id), 1) * 4  # 4 weeks per month
        for ri in recipe.ingredients.all():
            ingredient = ri.ingredient
            base_qty = ri.quantity * multiplier #* ingredient.conversion_to_base
            ingredient_totals[ri] += base_qty

    purchase_totals = {}
    for ingredient, total_base_qty in ingredient_totals.items():
        purchase_qty = total_base_qty #* ingredient.conversion_to_purchase
        purchase_totals[ingredient] = purchase_qty

    return purchase_totals

