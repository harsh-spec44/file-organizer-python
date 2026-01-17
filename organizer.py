import os
import shutil

# File type categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".wmv"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Programs": [".exe", ".msi", ".apk"],
}

def get_category(filename):
    ext = os.path.splitext(filename)[1].lower()

    for category, extensions in FILE_TYPES.items():
        if ext in extensions:
            return category
    return "Others"

def organize_folder(folder_path):
    if not os.path.exists(folder_path):
        print(" Folder does not exist!")
        return

    files = os.listdir(folder_path)

    for file in files:
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            category = get_category(file)

            category_folder = os.path.join(folder_path, category)

            # Create folder if not exists
            if not os.path.exists(category_folder):
                os.mkdir(category_folder)

            # Move file
            shutil.move(file_path, os.path.join(category_folder, file))
            print(f"Moved: {file} → {category}/")

    print("\n Folder organized successfully!")

if __name__ == "__main__":
    print(" PYTHON FILE ORGANIZER")
    folder = input("Enter folder path to organize:- ").strip()
    organize_folder(folder)
