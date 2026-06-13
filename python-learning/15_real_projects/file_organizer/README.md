# File Organizer

Create a script that organizes files in a directory based on their extensions.

## Requirements
1. Ask the user for a directory path to organize.
2. Scan the directory for all files.
3. Create subdirectories for different file types (e.g., `Images`, `Documents`, `Audio`, `Video`, `Others`).
4. Move files into their respective subdirectories based on their extension.

## Hints
- Use the `os` and `shutil` modules.
- `os.listdir()` to get files.
- `os.path.splitext()` to get the file extension.
- `os.makedirs()` to create directories.
- `shutil.move()` to move files.
