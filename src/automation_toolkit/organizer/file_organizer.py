import shutil
from pathlib import Path

FILE_CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".ogg"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Spreadsheets": {".csv", ".xls", ".xlsx", ".ods"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".java", ".cpp"},
}


def get_category(file_path: Path) -> str:
    """Identify a file category using its extension."""
    extension = file_path.suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def get_unique_destination(destination: Path) -> Path:
    """Find a destination filename that does not already exist."""
    if not destination.exists():
        return destination

    counter = 1

    while True:
        candidate = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )

        if not candidate.exists():
            return candidate

        counter += 1


def organize_folder(folder_path: str | Path, dry_run: bool = True) -> dict:
    """Organize files into category folders."""
    folder = Path(folder_path).expanduser().resolve()

    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder}")

    if not folder.is_dir():
        raise NotADirectoryError(f"Path is not a directory: {folder}")

    results = {
        "organized": [],
        "skipped": [],
        "errors": [],
        "dry_run": dry_run,
    }

    try:
        entries = list(folder.iterdir())
    except OSError as error:
        raise OSError(f"Cannot access folder: {folder}") from error

    for file_path in entries:
        try:
            if not file_path.is_file():
                results["skipped"].append(str(file_path))
                continue

            category = get_category(file_path)
            category_folder = folder / category

            destination = get_unique_destination(category_folder / file_path.name)

            if dry_run:
                results["organized"].append(
                    {
                        "source": str(file_path),
                        "destination": str(destination),
                    }
                )
                continue

            category_folder.mkdir(exist_ok=True)

            destination = get_unique_destination(category_folder / file_path.name)

            shutil.move(str(file_path), str(destination))

            results["organized"].append(
                {
                    "source": str(file_path),
                    "destination": str(destination),
                }
            )

        except OSError as error:
            results["errors"].append(
                {
                    "file": str(file_path),
                    "error": str(error),
                }
            )

    return results
