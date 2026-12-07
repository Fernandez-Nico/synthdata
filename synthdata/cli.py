import argparse
import json
from pathlib import Path

from synthdata.exporters import export_records
from synthdata.generator import generate_records


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generador CLI de datos sintéticos desde esquemas JSON.")
    parser.add_argument("--schema", required=True, type=Path, help="Ruta al archivo JSON de esquema.")
    parser.add_argument("--rows", type=int, default=10, help="Cantidad de filas a generar.")
    parser.add_argument("--format", choices=["json", "csv"], default="json", help="Formato de salida.")
    parser.add_argument("--seed", type=int, default=None, help="Semilla para resultados reproducibles.")
    parser.add_argument("--out", required=True, type=Path, help="Ruta del archivo de salida.")
    return parser


def run() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.rows <= 0:
        parser.error("--rows debe ser mayor que 0.")

    schema = json.loads(args.schema.read_text(encoding="utf-8"))
    records = generate_records(schema=schema, rows=args.rows, seed=args.seed)
    export_records(records=records, output_path=args.out, fmt=args.format)
    print(f"Generados {len(records)} registros en '{args.out}' ({args.format}).")