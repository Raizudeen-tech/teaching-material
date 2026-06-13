import os
import shutil

# Dictionary mapping folder names to extensions
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Video": [".mp4", ".mkv", ".avi", ".mov"],
    "Archives": [".zip", ".tar", ".gz", ".rar"]
}

def organize_directory(directory_path):
    # TODO: Check if directory exists
    # TODO: Iterate through all files in directory
    # TODO: Get file extension
    # TODO: Determine category
    # TODO: Create category folder if it doesn't exist
    # TODO: Move file
    pass

def main():
    print("--- File Organizer ---")
    # TODO: Get directory path from user
    # TODO: Call organize_directory
    pass

if __name__ == "__main__":
    main()
