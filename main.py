
import argparse

from pathlib import Path

from scanner import scan_files

from organizer import organize_files

from duplicate import (
    find_duplicates,
    display_duplicates,
    move_duplicates
)

from logger import log_action, log_error


def main():

    parser = argparse.ArgumentParser(
        description="Automated File Organizer"
    )

    parser.add_argument(
        "--folder",
        default="test_files",
        help="Target folder"
    )

    parser.add_argument(
        "--execute",
        action="store_true",
        help="Actually move files"
    )

    args = parser.parse_args()

    folder = Path(args.folder).resolve()

    if not folder.exists() or not folder.is_dir():
        print("Invalid folder!")
        return

    dry_run = not args.execute

    print("\nScanning files...")

    try:

        files = scan_files(folder)

        print("Total files:", len(files))

        print("\nChecking duplicates...")

        duplicates = find_duplicates(folder)

        display_duplicates(duplicates)

        move_duplicates(
    duplicates,
    folder,
    dry_run=dry_run
)

        print("\nOrganizing files...")

        organize_files(
            files,
            folder,
            dry_run=dry_run
        )

        if dry_run:
            print("\nDry run completed. No files were moved.")
        else:
            print("\nFile organization completed.")

        log_action(
            f"Scan completed. Files: {len(files)}. "
            f"Duplicate groups: {len(duplicates)}. "
            f"Dry run: {dry_run}"
        )

    except Exception as error:

        print("Error:", error)

        log_error(str(error))


if __name__ == "__main__":
    main()
