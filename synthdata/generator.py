import random
from typing import Any


def generate_records(schema: dict[str, Any], rows: int, seed: int | None = None) -> list[dict[str, Any]]:
    rng = random.Random(seed)
    fields: dict[str, dict[str, Any]] = schema.get("fields", {})
    records: list[dict[str, Any]] = []

    for _ in range(rows):
        row: dict[str, Any] = {}
        for field_name, config in fields.items():
            field_type = config.get("type")

            if field_type == "int":
                row[field_name] = rng.randint(config.get("min", 0), config.get("max", 100))
            elif field_type == "float":
                low = config.get("min", 0.0)
                high = config.get("max", 1.0)
                decimals = config.get("decimals", 2)
                row[field_name] = round(rng.uniform(low, high), decimals)
            elif field_type == "bool":
                row[field_name] = rng.choice([True, False])
            elif field_type == "enum":
                values = config.get("values", [])
                if not values:
                    raise ValueError(f"El campo '{field_name}' de tipo 'enum' necesita 'values'.")
                row[field_name] = rng.choice(values)
            else:
                raise ValueError(f"Tipo de campo no soportado: '{field_type}'")

        records.append(row)

    return records