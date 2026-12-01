import sys
from pathlib import Path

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
    pass

def confirm_deletion(filepath) -> bool:
    return False

def delete_file(filepath) -> None:
    pass

if __name__ == "__main__":
    main()