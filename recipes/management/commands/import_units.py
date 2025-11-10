from django.core.management.base import BaseCommand
from recipes.models import Unit
from recipes.utils.import_helpers import import_from_csv

class Command(BaseCommand):
    help = "Import unit definitions from a CSV file"

    def handle(self, *args, **options):
        csv_path = "recipes/data/units.csv"
        created, skipped = 0, 0
        for row in import_from_csv(csv_path):
            obj, created_flag = Unit.objects.get_or_create(
                name=row["name"],
                defaults={
                    "plural_name": row.get("plural_name") or None,
                    "abbreviation": row.get("abbreviation") or None,
                    "category": row.get("category") or None,
                },
            )
            if created_flag:
                created += 1
            else:
                skipped += 1
        self.stdout.write(self.style.SUCCESS(f"✅ {created} new, {skipped} skipped."))

