import csv
from pathlib import Path


def read_csv(file_path: str | Path) -> dict:
    """Read a CSV file and return its headers and rows."""
    path = Path(file_path).expanduser().resolve()

    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    try:
        with path.open("r", newline="", encoding="utf-8-sig") as csv_file:
            reader = csv.DictReader(csv_file)

            if not reader.fieldnames:
                raise ValueError("CSV file is empty or has no headers.")

            rows = list(reader)

        return {
            "columns": reader.fieldnames,
            "rows": rows,
            "row_count": len(rows),
            "column_count": len(reader.fieldnames),
        }

    except UnicodeDecodeError as error:
        raise ValueError("CSV file must use UTF-8 encoding.") from error


def export_csv(
    file_path: str | Path,
    columns: list[str],
    rows: list[dict],
) -> None:
    """Export data into a CSV file."""
    path = Path(file_path).expanduser().resolve()

    if not columns:
        raise ValueError("At least one column is required.")

    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
