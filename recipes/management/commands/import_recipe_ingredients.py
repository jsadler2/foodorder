import csv
from django.core.management.base import BaseCommand
from recipes.models import Recipe, Ingredient, Unit, RecipeIngredient
from recipes.utils.import_helpers import import_from_csv


class Command(BaseCommand):
    help = "Import recipe_ingredients from a CSV file"

    def handle(self, *args, **options):
        csv_path = "recipes/data/recipe_ingredients.csv"
        ri_created, skipped = 0,0

        for row in import_from_csv(csv_path):
            recipe, r_created = Recipe.objects.get_or_create(name=row["recipe"])
            ingredient, i_created = Ingredient.objects.get_or_create(name=row["ingredient"])
            unit, u_created = Unit.objects.get_or_create(name=row["unit"])
            
            obj, created_flag = RecipeIngredient.objects.get_or_create(
                recipe=recipe,
                ingredient=ingredient,
                unit=unit,
                quantity=row["quantity"],
            )
            if created_flag:
                ri_created += 1
            else:
                skipped += 1

        self.stdout.write(self.style.SUCCESS(
            f"✅ {ri_created} new recipe_ingrediente, {skipped} skipped."
        )) 
