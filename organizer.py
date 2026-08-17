from categories import EXTENSIONS
import shutil, pathlib
from utils import (
    choose_folder,
    pause
)

statistics = {
    "Images": 0,
    "Documents": 0,
    "Videos": 0,
    "Music": 0,
    "Archives": 0,
    "Programs": 0,
    "Others": 0
}

def files_to_organize(folder: pathlib.Path) -> dict | None:
    files_to_organize = {}

    with open("ignore_paths.txt", mode="r", encoding="UTF-8") as file:
        paths = [line.strip() for line in file.readlines() if line.strip()]

    try:
        for item in folder.iterdir():
            if item.is_dir():
                continue

            if str(item) in paths:
                continue

            suffix = item.suffix.lower()

            category = EXTENSIONS.get(suffix, "Others")

            destination = folder / category

            if item.parent == destination:
                continue

            files_to_organize[item] = {"destination": destination, "category":category}

        return files_to_organize
    except FileNotFoundError:
        print(f"Error: '{folder.name}' not found (it may have been moved or deleted)")
        return None

def organize_files(folder: pathlib.Path):
    for key in statistics:
        statistics[key] = 0

    try:
        if not files_to_organize(folder):
            print("============ ORGANIZATION REPORT ============\n")

            print("No files need to be organized.")

            print(f"\n📦 Total Files Organized : {sum(statistics.values())}")

            print("\n============== END OF REPORT ===============")
            return

        for item, info in files_to_organize(folder).items():
            info["destination"].mkdir(exist_ok=True)
        
            if not (info["destination"] / item.name).exists():
                shutil.move(item, info["destination"] / item.name)
            else:
                i = 1
                while True:
                    new_name = f"{item.stem} ({i}){item.suffix}"                                                                                                                 

                    if (info["destination"] / new_name).exists():
                        i += 1
                        continue

                    shutil.move(item, info["destination"] / new_name)
                    break

            statistics[info["category"]] += 1

        print("============ ORGANIZATION COMPLETE ============\n")

        print(f"Working Folder: {folder.name}\n")

        print("📊 Statistics\n")

        for category, count in statistics.items():
            print(f"📁 {category:<12}: {count}")
        
        print(f"\n📦 Total Files Organized : {sum(statistics.values())}")

        print("\n============== END OF REPORT ===============")
    except FileNotFoundError:
        print(f"Error: '{folder.name}' not found (it may have been moved or deleted)")

def preview_files(folder: pathlib.Path):
    try:
        files_to_organize_var = files_to_organize(folder)
        if not files_to_organize_var:
            print("============ ORGANIZATION REPORT ============\n")

            print("No files need to be organized.")

            print("\n============== END OF REPORT ===============")
            return

        print("============ ORGANIZATION PREVIEW ============\n")

        for item, info in files_to_organize_var.items():
            print(f"📄 {item.name}")
            print(f"   → {info['category']}/{item.name}\n")
        
        print("----------------------------------------------")
        print(f"Files to organize: {len(files_to_organize_var)}\n")
        print("===============================================")

        while True:
            choice = input("Do you want to organize these files? (Y/N): ").lower()
            if choice not in ("y", "n"):
                print("Please enter Y or N")
                continue

            if choice == "y":
                organize_files(folder)
                return
            
            if choice == "n":
                print("Organization cancelled.")
                return

    except FileNotFoundError:
        print(f"Error: '{folder.name}' not found (it may have been moved or deleted)")
