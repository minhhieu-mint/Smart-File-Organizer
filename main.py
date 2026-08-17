from organizer import (
    organize_files,
    choose_folder,
    pause,
    preview_files
)

from ignore import manage_ignored_paths

current_folder = None

while True:
    print(f"""
    ================ SMART FILE ORGANIZER ================

    Current Folder : {current_folder.name if current_folder else "Not Selected"}

    1. Select Working Folder

    2. Organize Files

    3. Preview

    4. Manage Ignored Paths

    5. Exit

    ======================================================
    """)

    choice = input("Enter a number (1-5): ")

    if choice not in ("1", "2", "3", "4", "5"):
        print("Please enter a number from 1 to 5!")
        continue

    if choice == "1":
        while True:
            folder_name = input("Enter working folder: ")

            current_folder = choose_folder(folder_name)

            if current_folder:
                break
        continue

    if choice == "5":
        print("Program exited")
        break

    if current_folder is None:
        print("Please select a working folder first!")
        continue

    if choice == "2":
        organize_files(current_folder)
        pause()

    if choice == "3":
        preview_files(current_folder)
        pause()

    if choice == "4":
        manage_ignored_paths(current_folder)
        

