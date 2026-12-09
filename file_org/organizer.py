
import shutil
from pathlib import Path

FILE_TYPES = {
    "Documents": [".pdf", ".docx", ".txt", ".doc"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav"],
    "Spreadsheets": [".xlsx", ".csv", ".xls"],
    "Archives": [".zip", ".rar", ".7z"]
}


def get_category(file):

    extension = file.suffix.lower()

    for category, extensions in FILE_TYPES.items():

        if extension in extensions:
            return category

    return "Others"


def get_unique_path(destination):

    if not destination.exists():
        return destination

    counter = 1

    while True:

        new_path = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )

        if not new_path.exists():
            return new_path

        counter += 1


def organize_files(files, folder, dry_run=True):

    for file in files:

        category = get_category(file)

        destination_folder = folder / category

        destination = destination_folder / file.name

        # Avoid moving a file into its own category folder
        if file.parent == destination_folder:
            continue

        destination = get_unique_path(destination)

        if dry_run:

            print(f"[DRY RUN] {file} -> {destination}")

        else:

            destination_folder.mkdir(
                parents=True,
                exist_ok=True
            )

            shutil.move(str(file), str(destination))

            print(f"[MOVED] {file.name} -> {destination}")
