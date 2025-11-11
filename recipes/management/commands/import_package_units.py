import csv
from django.core.management.base import BaseCommand
from recipes.models import Unit, PackageUnit
from recipes.utils.import_helpers import import_from_csv


class Command(BaseCommand):
    help = "Import recipe_ingredients from a CSV file"

    def handle(self, *args, **options):
        csv_path = "recipes/data/package_units.csv"
        created, skipped = 0,0

        for row in import_from_csv(csv_path):
            purchase_unit, u_created = Unit.objects.get_or_create(name=row["purchase_unit"])

            obj, created_flag = PackageUnit.objects.get_or_create(
                name=row["name"],
                purchase_unit=purchase_unit,
                quantity=row["quantity"],
                description=row.get("description"),
            )
            if created_flag:
                created += 1
            else:
                skipped += 1

        self.stdout.write(self.style.SUCCESS(
            f"✅ {created} new package units, {skipped} skipped."
        )) 
