import sys

def main() -> None:
    args = sys.argv

    if len(args) != 2:
        print("Usage: python main.py directory")
        exit(1)

    # try invoking scan_dir function and pass in dir name
    # except dir not found then print dir not found

    print("Test")

def scan_dir() -> None:
    pass

if __name__ == "__main__":
    main()