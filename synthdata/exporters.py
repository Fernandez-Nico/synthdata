import csv
import json
from pathlib import Path
from typing import Any


def export_records(records: list[dict[str, Any]], output_path: Path, fmt: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if fmt == "json":
        output_path.write_text(json.dumps(records, indent=2, ensure_ascii=False), encoding="utf-8")
    elif fmt == "csv":
        if not records:
            output_path.write_text("", encoding="utf-8")
            return
        fieldnames = list(records[0].keys())
        with output_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(records)
    else:
        raise ValueError(f"Formato no soportado: '{fmt}'")