import sys
from pathlib import Path
import hashlib

def main() -> None:
    args = sys.argv

    if len(args) != 2:
        print("Usage: python main.py directory")
        sys.exit(1)

    directory = Path.cwd() if args[1] == "." else Path(args[1])

    if not verify_dir(directory):
        print("Directory cannot be accessed!")
        exit(1)
    else:
        print("Found directory")
        print("Beginning operation...")

    scan_dir(directory)


def verify_dir(directory: Path) -> bool:
    return directory.is_dir()

def scan_dir(directory: Path) -> None:
    hashes = []

    for item in directory.rglob("*"):
        hash = hashlib.sha256(str(item).encode("utf-8")).hexdigest()
        if hash in hashes:
            if (confirm_deletion(item)):
                delete_file(item)
        else:
            hashes.append(hash)

def confirm_deletion(filepath: Path) -> bool:
    while True:
        response = input(f"Found duplicate: {filepath}. Would you like to delete? (y/n): ").lower().strip()
        if response == "y":
            return True
        elif response == "n":
            return False
        else:
            continue

def delete_file(filepath: Path) -> None:
    filepath.unlink()

if __name__ == "__main__":
    main()
