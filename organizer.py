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

def organize_files(folder: pathlib.Path):
    try:
        for key in statistics:
            statistics[key] = 0
            
        for item in folder.iterdir():
            if item.is_dir():
                continue
            suffix = item.suffix.lower()

            category = EXTENSIONS.get(suffix, "Others")

            destination = folder / category

            destination.mkdir(exist_ok=True)
        
            if not (destination / item.name).exists():
                shutil.move(item, destination / item.name)
            else:
                i = 1
                while True:
                    new_name = f"{item.stem} ({i}){item.suffix}"

                    if (destination / new_name).exists():
                        i += 1
                        continue

                    shutil.move(item, destination / new_name)
                    break

            statistics[category] += 1

        print("============ ORGANIZATION COMPLETE ============\n")

        print(f"Working Folder: {folder.name}\n")

        print("📊 Statistics\n")

        for category, count in statistics.items():
            print(f"📁 {category:<12}: {count}")
        
        print(f"\n📦 Total Files Organized : {sum(statistics.values())}")

        print("\n============== END OF REPORT ===============")
    except FileNotFoundError:
        print(f"Error: '{folder.name}' not found (it may have been moved or deleted)")

    

