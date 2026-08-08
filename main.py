from organizer import (
    organize_files,
    choose_folder,
    pause,
    preview_files
)

current_folder = None

while True:
    print(f"""
    ================ SMART FILE ORGANIZER ================

    Current Folder : {current_folder.name if current_folder else "Not Selected"}

    1. Select Working Folder

    2. Organize Files

    3. Preview

    4. Exit

    ======================================================
    """)

    choice = input("Enter a number (1-4): ")

    if choice not in ("1", "2", "3", "4"):
        print("Please enter a number from 1 to 3!")
        continue

    if choice == "1":
        while True:
            folder_name = input("Enter working folder: ")

            current_folder = choose_folder(folder_name)

            if current_folder:
                break
        continue

    if choice == "4":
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
        

