import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)

def direct_for_work_proj(directory: Path, prefix: str = "") -> None:

    try:
        items = sorted(
            directory.iterdir(),
            key=lambda x: (not x.is_dir(), x.name.lower())
        )
    except PermissionError:
        print(f"{prefix}{Fore.RED}┗ 🚫 [Access to the directory is denied]")
        return

    count = len(items)
    for index, item in enumerate(items):
        is_last = index == count - 1
        connector = "┗ " if is_last else "┣ "

        if item.is_dir():
            print(f"{prefix}{connector}📂 {Fore.BLUE}{Style.BRIGHT}{item.name}")
            extension = "   " if is_last else "┃  "
            direct_for_work_proj(item, prefix + extension)
        else:
            print(f"{prefix}{connector}📜 {Fore.GREEN}{item.name}")

def main() -> None:
    if len(sys.argv) < 2:
        print(f"{Fore.RED}ERROR: Directory path not provided")
        print(f"{Fore.YELLOW}Usage: python main.py <path_to_directory>")
        sys.exit(1)

    input_path = Path(sys.argv[1]).resolve()

    if not input_path.exists():
        print(f"{Fore.RED}ERROR: The specified path '{sys.argv[1]}' does not exist.")
        sys.exit(1)

    if not input_path.is_dir():
        print(f"{Fore.RED}ERROR: The path '{sys.argv[1]}' does not lead to a directory.")
        sys.exit(1)

    print(f"📦 {Fore.CYAN}{Style.BRIGHT}{input_path.name}")
    direct_for_work_proj(input_path)

if __name__ == "__main__":
    main()
