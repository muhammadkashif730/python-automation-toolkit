import argparse
import sys

from automation_toolkit.organizer.file_organizer import organize_folder


def main():
    parser = argparse.ArgumentParser(
        description="Organize files into folders based on file type."
    )

    parser.add_argument(
        "folder",
        help="Path to the folder you want to organize.",
    )

    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually move files. Without this flag, preview only.",
    )

    args = parser.parse_args()

    try:
        result = organize_folder(args.folder, dry_run=not args.apply)

        if result["dry_run"]:
            print("\nPREVIEW MODE — No files were moved.")
        else:
            print("\nORGANIZATION COMPLETE.")

        print(f"\nFiles processed: {len(result['organized'])}")

        for item in result["organized"]:
            print(f"  {item['source']} -> {item['destination']}")

        if result["errors"]:
            print(f"\nErrors: {len(result['errors'])}")
            for error in result["errors"]:
                print(f"  {error['file']}: {error['error']}")

    except (FileNotFoundError, NotADirectoryError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
