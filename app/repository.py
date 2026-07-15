import csv
from models import Part

def load_parts(filename, category):
    parts = []

    with open(filename, encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)

        for row in reader:

            spec = {}

            for k, v in row.items():
                if k not in ("name", "price"):
                    spec[k] = v

            parts.append(
                Part(
                    name=row["name"],
                    category=category,
                    price=int(row["price"]),
                    spec=spec
                )
            )

    return parts