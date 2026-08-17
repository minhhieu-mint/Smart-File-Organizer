import pathlib
from utils import pause

def show_ignored_paths():
    with open("ignore_paths.txt", mode="r", encoding="UTF-8") as file:
        paths = [line.strip() for line in file.readlines() if line.strip()]

        if not paths:
            print("============ IGNORED PATHS ============\n")
            print("No ignored paths.")
            print("\n========================================")
            return
        
        print("============ IGNORED PATHS ============\n")

        for number, path in enumerate(paths, start=1):
            print(f"{number}. {path}")
        
        print("\n----------------------------------------")
        print(f"Total ignored paths: {len(paths)}")
        print("\n========================================")

def add_ignore_path(folder: pathlib.Path):
    with open("ignore_paths.txt", mode="r", encoding="UTF-8") as file:
        paths = [pathlib.Path(line.strip()) for line in file.readlines() if line.strip()]

    while True:
        filename = pathlib.Path(input(
        "Enter file path to ignore "
        "(e.g. report.pdf or Documents/report.pdf): "
        ))

        destination = folder / filename

        if not destination.exists():
            print("✗ Error: Path does not exist.")
            continue

        if destination.is_dir():
            print("✗ Path is not a file.")
            continue

        if destination in paths:
            print("✗ This path is already ignored.")
            continue

        break

    with open("ignore_paths.txt", mode="a", encoding="UTF-8") as file:
        file.write(f"{str(destination)}\n")
        print("✓ Path added to ignore list.")


def unignore_path():
    with open("ignore_paths.txt", mode="r", encoding="UTF-8") as file:
        paths = [line.strip() for line in file.readlines() if line.strip()]

        if not paths:
            print("============ IGNORED PATHS ============\n")
            print("No ignored paths.")
            print("\n========================================")
            return
        
        print("============ IGNORED PATHS ============\n")

        for number, path in enumerate(paths, start=1):
            print(f"{number}. {path}")

        choice = input("\nEnter path number to unignore: ")

        if choice not in [str(number) for number in range(1, len(paths) + 1)]:
            print("Invalid choice.")
            return

        paths.pop(int(choice) - 1)
    
    with open("ignore_paths.txt", mode="w", encoding="UTF-8") as file:
        file.writelines([f"{path}\n" for path in paths])
        print("✓ Ignored path removed successfully.")

def unignore_all_paths():
    with open("ignore_paths.txt", mode="r", encoding="UTF-8") as file:
        paths = [line.strip() for line in file.readlines() if line.strip()]

        if not paths:
            print("No ignored paths found.")
            return
    
    while True:
        confirm = input("Are you sure you want to remove all ignored paths? (Y/N):").lower().strip()

        if confirm not in ("y", "n"):
            print("✗ Invalid input. Please enter Y or N.")
            continue
        
        if confirm == "y":
            with open("ignore_paths.txt", mode="w", encoding="UTF-8") as file:
                print("✓ All ignored paths have been removed.")
                return
        
        if confirm == "n":
            print("✗ Operation cancelled.")
            return

def manage_ignored_paths(folder: pathlib.Path):
    while True:
        print(f'''
        ============ MANAGE IGNORED PATHS ============

        Current folder: {folder.name}

        1. Show ignored paths
        2. Ignore a path
        3. Unignore a path
        4. Unignore all paths
        5. Back

        ===============================================
''')

        choice = input("\nEnter a number (1-5): ")

        if choice not in ("1","2", "3", "4", "5"):
            print("Please enter a number from 1 to 5!")
            pause()
            continue

        if choice == "1":
            show_ignored_paths()
            pause()
            continue

        if choice == "2":
            add_ignore_path(folder)
            pause()
            continue

        if choice == "3":
            unignore_path()
            pause()
            continue

        if choice == "4":
            unignore_all_paths()
            pause()
            continue

        if choice == "5":
            return
        



