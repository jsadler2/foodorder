import csv
from django.core.management.base import BaseCommand
from recipes.models import Ingredient, PackageUnit, Unit
from recipes.utils.import_helpers import import_from_csv


class Command(BaseCommand):
    help = "Import recipe_ingredients from a CSV file"

    def handle(self, *args, **options):
        csv_path = "recipes/data/ingredients.csv"
        created, skipped = 0,0

        for row in import_from_csv(csv_path):
            purchase_unit, u_created = Unit.objects.get_or_create(name=row["purchase_unit"])
            package_unit, pku_created = PackageUnit.objects.get_or_create(name=row["package_unit"])
            obj, created_flag = Ingredient.objects.get_or_create(
                name=row["name"],
                package_unit=package_unit,
                category=row.get("category"),
                purchase_unit=purchase_unit,
                density=row["density"],
            )
            if created_flag:
                created += 1
            else:
                skipped += 1

        self.stdout.write(self.style.SUCCESS(
            f"✅ {created} new ingredients, {skipped} skipped."
        )) 
