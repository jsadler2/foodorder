import csv

def import_from_csv(csv_path):
    """Read CSV and yield non-comment, non-empty rows as dicts."""
    with open(csv_path, newline='', encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if not row or not row[next(iter(row))].strip().startswith("#"):
                yield {k.strip(): v.strip() for k, v in row.items() if v is not None}
