
import hashlib
from collections import defaultdict
import shutil


def calculate_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


# Find duplicate files
def find_duplicates(folder):

    hash_map = defaultdict(list)

    for file in folder.rglob("*"):

        if file.is_file():

            # Ignore files already in Duplicate_Review
            if "Duplicate_Review" in file.parts:
                continue

            try:
                file_hash = calculate_hash(file)
                hash_map[file_hash].append(file)

            except OSError as error:
                print(f"Could not read {file}: {error}")

    duplicates = {}

    for file_hash, files in hash_map.items():

        if len(files) > 1:
            duplicates[file_hash] = files

    return duplicates


# Display duplicate files
def display_duplicates(duplicates):

    if not duplicates:
        print("No duplicate files found!")
        return

    print("\nDuplicate files found:")

    for file_hash, files in duplicates.items():

        print("\nHash:", file_hash)

        for file in files:
            print("  ", file)


# Move duplicate candidates to review folder
def move_duplicates(duplicates, folder, dry_run=True):

    review_folder = folder / "Duplicate_Review"

    for file_hash, files in duplicates.items():

        original = files[0]

        print("\nOriginal:", original.name)

        for duplicate in files[1:]:

            destination = review_folder / duplicate.name

            counter = 1

            while destination.exists():
                destination = review_folder / (
                    f"{duplicate.stem}_{counter}{duplicate.suffix}"
                )
                counter += 1

            if dry_run:

                print(
                    f"[DRY RUN] {duplicate.name} -> {destination}"
                )

            else:

                review_folder.mkdir(
                    parents=True,
                    exist_ok=True
                )

                shutil.move(str(duplicate), str(destination))

                print(f"[MOVED DUPLICATE] {duplicate.name}")
