import csv
from django.core.management.base import BaseCommand
from recipes.models import Recipe
from recipes.utils.import_helpers import import_from_csv


class Command(BaseCommand):
    help = "Import recipe_ingredients from a CSV file"

    def handle(self, *args, **options):
        csv_path = "recipes/data/recipes.csv"
        r_created, skipped = 0,0

        for row in import_from_csv(csv_path):
            obj, created_flag = Recipe.objects.get_or_create(
                name=row["name"],
                description=row["description"],
                instructions=row["instructions"],
                n_servings=row["n_servings"],
            )
            if created_flag:
                r_created += 1
            else:
                skipped += 1

        self.stdout.write(self.style.SUCCESS(
            f"✅ {r_created} new recipes, {skipped} skipped."
        )) 
