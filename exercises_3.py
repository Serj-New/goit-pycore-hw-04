import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)

def print_directory_structure(path: Path, indent: str = ""):
    for item in path.iterdir():
        if item.is_dir():
            print(Fore.BLUE + indent + f"[DIR] {item.name}")
            print_directory_structure(item, indent + "  ")
        else:
            print(Fore.GREEN + indent + f"{item.name}")

def main():
    if len(sys.argv) < 2:
        print("Вкажіть шлях до директорії")
        return

    path = Path(sys.argv[1])
    
    if not path.exists():
        print("Шлях не існує")
        return
    
    if not path.is_dir():
        print("Це не директорія")
        return
    
    print_directory_structure(path)

if __name__ == "__main__":
    main()