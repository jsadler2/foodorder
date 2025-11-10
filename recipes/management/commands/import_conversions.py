import csv
from django.core.management.base import BaseCommand
from recipes.models import Unit, UnitConversion
from recipes.utils.import_helpers import import_from_csv


class Command(BaseCommand):
    help = "Import standard unit conversions from a CSV file into the Unit and UnitConversion tables."

    def handle(self, *args, **options):
        csv_path = "recipes/data/standard_conversions.csv"
        created_units, created_conversions, skipped = 0, 0, 0

        for row in import_from_csv(csv_path):
            from_unit, u1_created = Unit.objects.get_or_create(name=row["from_unit"])
            to_unit, u2_created = Unit.objects.get_or_create(name=row["to_unit"])
            created_units += int(u1_created) + int(u2_created)

            obj, created_flag = UnitConversion.objects.get_or_create(
                from_unit=from_unit,
                to_unit=to_unit,
                defaults={
                    "factor": float(row["factor"]),
                    "note": row.get("note") or "",
                },
            )
            if created_flag:
                created_conversions += 1
            else:
                skipped += 1

        self.stdout.write(self.style.SUCCESS(
            f"✅ {created_units} new units, {created_conversions} conversions, {skipped} skipped."
        )) 
