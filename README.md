# 📂 Smart File Organizer

A simple command-line file organizer built with Python, `pathlib`, and `shutil`.

---

## 📖 Description

Smart File Organizer is a command-line program that automatically organizes files into different categories based on their file extensions.

Users can select a working folder and let the program organize files automatically. Before organizing, users can also preview the changes and decide whether to continue.

The program also provides an ignore system that allows users to prevent specific file paths from being organized.

This project was built to practice Python file management, path handling, validation, modular programming, and CLI design.

---

## ✨ Features

### 📁 File Organization

- Select a working folder
- Automatically categorize files based on their extensions
- Automatically create category folders
- Automatically rename duplicate file names
- Skip folders during organization
- Skip ignored paths
- Display organization statistics
- Display an organization report

### 👀 Preview

- Preview files that are going to be organized
- Show the destination category for each file
- Review changes before organizing
- Choose whether to continue with the organization

### 🚫 Ignore Paths

- Ignore specific file paths
- Show all ignored paths
- Unignore a specific path
- Unignore all paths
- Store ignored paths in `ignored_paths.txt`

---

## 🛠 Technologies

- Python
- `pathlib`
- `shutil`
- Dictionaries
- File I/O
- Exception handling
- CLI

---

## 📂 Project Structure

```text
project/
│
├── main.py
├── organizer.py
├── categories.py
├── ignore.py
├── utils.py
├── ignored_paths.txt
└── README.md
```

### File Description

- `main.py` → Main menu and overall program flow.
- `organizer.py` → File organization and preview logic.
- `categories.py` → File extension categories.
- `ignore.py` → Ignore path management.
- `utils.py` → Helper functions.
- `ignored_paths.txt` → Stores paths that should be ignored.
- `README.md` → Project documentation.

---

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/minhhieu-mint/Smart-File-Organizer.git
```

### 2. Open the project folder

```bash
cd Smart-File-Organizer
```

### 3. Run the program

```bash
python main.py
```

---

## 📸 Preview

### Main Menu

```text
================ SMART FILE ORGANIZER ================

Current Folder : test_folder

1. Select Working Folder

2. Organize Files

3. Preview

4. Manage Ignored Paths

5. Exit

======================================================
```

### Manage Ignored Paths

```text
============ MANAGE IGNORED PATHS ============

1. Show ignored paths
2. Ignore a path
3. Unignore a path
4. Unignore all paths
5. Back

===============================================
Choose an option:
```

### Organization Report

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

### Python

- `pathlib.Path`
- `Path.iterdir()`
- `Path.mkdir()`
- `Path.exists()`
- `Path.is_file()`
- `Path.stem`
- `Path.suffix`
- `shutil.move()`
- Dictionary lookup with `.get()`
- File reading and writing
- Exception handling
- Input validation

### File Management

- Working with file paths
- Creating directories automatically
- Moving files
- Handling duplicate file names
- Reading and writing text files
- Maintaining an ignore list

### Project Development

- CLI program design
- Project modularization
- Separating responsibilities between modules
- Designing functions
- Git and GitHub
- Git commits
- Git tags
- Versioning

---

## 📌 Version

**Current Version: `v1.1.0`**

### v1.1.0

Added:

- 👀 File Preview
- 🚫 Ignore Path Management
- ➕ Ignore a path
- ➖ Unignore a path
- 🗑️ Unignore all paths
- 📋 Improved CLI menu
- 🛠️ Improved path handling and validation

---

## 🔮 Future Improvements

Possible future features:

- Recursive folder organization
- Custom category configuration
- Organize files by creation/modification date
- Undo last organization
- Logging system
- Configuration file
- More advanced duplicate handling
- Graphical User Interface (GUI)

---

## 📊 Project Development

```text
v1.0.0
│
├── Basic file organization
├── Automatic category folders
├── Duplicate file handling
└── Organization report
│
↓
v1.1.0
│
├── Preview
├── Ignore paths
├── Unignore paths
├── Unignore all paths
└── Improved CLI
│
↓
v1.2.0
└── Future improvements
```

---

## 👨‍💻 Author

GitHub: https://github.com/minhhieu-mint