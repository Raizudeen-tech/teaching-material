import os
import shutil

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Video": [".mp4", ".mkv", ".avi", ".mov"],
    "Archives": [".zip", ".tar", ".gz", ".rar"],
    "Code": [".py", ".html", ".css", ".js", ".java", ".c", ".cpp"]
}

def get_category(extension):
    for category, extensions in CATEGORIES.items():
        if extension.lower() in extensions:
            return category
    return "Others"

def organize_directory(directory_path):
    if not os.path.exists(directory_path):
        print(f"Error: Directory '{directory_path}' does not exist.")
        return

    # Check if we have permission to write
    if not os.access(directory_path, os.W_OK):
        print(f"Error: Do not have permission to write to '{directory_path}'.")
        return

    files_moved = 0
    
    for filename in os.listdir(directory_path):
        file_path = os.path.join(directory_path, filename)
        
        # Skip directories, only process files
        if os.path.isdir(file_path):
            continue
            
        _, ext = os.path.splitext(filename)
        
        # Skip files without extensions if needed, or put them in 'Others'
        if not ext:
            category = "Others"
        else:
            category = get_category(ext)
            
        category_path = os.path.join(directory_path, category)
        
        # Create category folder if it doesn't exist
        if not os.path.exists(category_path):
            os.makedirs(category_path)
            print(f"Created directory: {category}")
            
        dest_path = os.path.join(category_path, filename)
        
        try:
            shutil.move(file_path, dest_path)
            print(f"Moved {filename} -> {category}/")
            files_moved += 1
        except Exception as e:
            print(f"Error moving {filename}: {e}")
            
    print(f"\nOrganization complete! Moved {files_moved} files.")

def main():
    print("=== File Organizer ===")
    print("Warning: This will move files in the specified directory.")
    path = input("Enter the directory path to organize: ")
    
    confirm = input(f"Are you sure you want to organize '{path}'? (y/n): ")
    if confirm.lower() == 'y':
        organize_directory(path)
    else:
        print("Operation cancelled.")

if __name__ == "__main__":
    main()
