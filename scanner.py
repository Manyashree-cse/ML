
from pathlib import Path

def scan_files(folder):

    folder = Path(folder)

    if not folder.exists():
        raise FileNotFoundError("Folder does not exist")

    files = []

    for file in folder.iterdir():

        if file.is_file():
            files.append(file)

    return files
