import pathlib, shutil

def choose_folder(folder: str) -> pathlib.Path | None:
    if not folder.strip():
        print("Folder name cannot be empty!")
        return None

    path_folder = pathlib.Path(folder)

    if not path_folder.exists():
        print("Folder does not exist!")
        return None
    
    if not path_folder.is_dir():
        print("This is not a folder!")
        return None
    
    return path_folder

def pause():
    input("Press enter to continue...")
