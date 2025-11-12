import math
from collections import defaultdict


def aggregate_ingredients(selected_recipes, weekly_frequencies):
    ingredient_totals = defaultdict(float)

    for recipe in selected_recipes:
        multiplier = weekly_frequencies.get(str(recipe.id), 1) * 4  # 4 weeks per month
        for ri in recipe.ingredients.all():
            purchase_quantity = ri.to_purchase_unit()
            unit = ri.ingredient.purchase_unit
            base_qty = purchase_quantity * multiplier  # * ingredient.conversion_to_base

            # Key by ingredient + unit (so all "Salt, teaspoon" entries combine)
            key = (ri, unit if unit else None)
            ingredient_totals[key] += base_qty

    return ingredient_totals


def get_num_packages(ingredient, total_qty):
    package_unit = ingredient.package_unit
    assert(ingredient.purchase_unit == package_unit.purchase_unit)
    num_packages = math.ceil(total_qty/package_unit.quantity)
    return num_packages
