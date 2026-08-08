# 📂 Smart File Organizer

A simple command-line Smart File Organizer built with Python, `pathlib`, and `shutil`.

---

## 📖 Description

- This is a simple command-line program for automatically organizing files.
- Users can select a working folder, and the program will sort files into different categories based on their file extensions.
- Category folders are created automatically if they do not already exist.
- Duplicate file names are handled automatically by renaming the new file.
- I built this project to practice file management using `pathlib`, `shutil`, dictionaries, and project modularization.

---

## ✨ Features

- Select a working folder
- Automatically categorize files
- Automatically create category folders
- Automatically rename duplicate files
- Display organization statistics
- Display success report

---

## 🛠 Technologies

- Python
- pathlib
- shutil
- Dictionary

---

## 📂 Project Structure

```text
project/
│
├── main.py
├── organizer.py
├── categories.py
├── utils.py
└── README.md
```

- `main.py` → User interface and program flow.
- `organizer.py` → File organization logic.
- `categories.py` → File extension categories.
- `utils.py` → Helper functions.
- `README.md` → Project documentation.

---

## 🚀 How to Run

1. Clone the repository.

2. Open the project folder.

3. Run:

```bash
python main.py
```

---

## 📸 Preview

```text
================ SMART FILE ORGANIZER ================

Current Folder : test_folder

1. Select Working Folder

2. Organize Files

3. Preview

4. Exit

======================================================
```

After organizing:

```text
============ ORGANIZATION COMPLETE ============

Working Folder: test_folder

📊 Statistics

📁 Images      : 5
📁 Documents   : 3
📁 Videos      : 2
📁 Music       : 1
📁 Archives    : 1
📁 Programs    : 0
📁 Others      : 2

📦 Total Files Organized : 14

============== END OF REPORT ==============
```

---

## 🎯 What I Learned

- `pathlib.Path`
- `Path.iterdir()`
- `Path.mkdir()`
- `Path.exists()`
- `Path.stem`
- `Path.suffix`
- `shutil.move()`
- Dictionary lookup with `.get()`
- Automatic duplicate file renaming
- Automatic folder creation
- CLI program design
- Project modularization

---

## 🔮 Future Improvements

- Recursive folder organization
- Custom category configuration
- Organize by creation date
- Undo last organization
- Logging
- Graphical User Interface (GUI)

---

## 👨‍💻 Author

GitHub: https://github.com/minhhieu-mint