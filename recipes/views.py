from django.shortcuts import render, get_object_or_404, redirect
from collections import defaultdict
from .models import Recipe
from .utils.view_helpers import aggregate_ingredients, get_num_packages


def recipe_list(request):
    recipes = Recipe.objects.all()
    return render(request, "recipes/list.html", {"recipes": recipes})


def recipe_detail(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)
    ingredients = recipe.ingredients.select_related("ingredient").all()
    return render(
        request,
        "recipes/detail.html",
        {
            "recipe": recipe,
            "ingredients": ingredients,
        },
    )


def meal_plan(request):
    recipes = Recipe.objects.all()

    if request.method == "POST":
        # Parse user selections from form
        weekly_frequencies = {}
        for recipe in recipes:
            freq = request.POST.get(f"freq_{recipe.id}")
            if freq:
                try:
                    freq = int(freq)
                    if freq > 0:
                        weekly_frequencies[recipe.id] = freq
                except ValueError:
                    pass

        # Store selections in session (or pass via GET params)
        request.session["weekly_frequencies"] = weekly_frequencies
        return redirect("shopping_list")

    return render(request, "recipes/meal_plan.html", {"recipes": recipes})


def shopping_list(request):

    weekly_frequencies = request.session.get("weekly_frequencies", {})
    selected_recipes = Recipe.objects.filter(id__in=weekly_frequencies.keys())

    purchase_totals = aggregate_ingredients(selected_recipes, weekly_frequencies)

    ingredient_list = []
    for (ingredient, unit), total_qty in purchase_totals.items():
        num_packages = get_num_packages(ingredient.ingredient, total_qty)
        ingredient_list.append(
            {"ingredient": ingredient,
             "unit": unit,
             "amount": total_qty,
             "num_packages": num_packages,
             }
        )

    return render(
        request,
        "recipes/shopping_list.html",
        {
            "ingredient_list": ingredient_list,
            "weekly_frequencies": weekly_frequencies,
            "recipes": selected_recipes,
        },
    )
