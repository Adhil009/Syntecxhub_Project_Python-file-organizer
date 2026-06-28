import os
import shutil

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    "Videos": [".mp4", ".mkv", ".flv", ".avi", ".mov"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Data": [".csv", ".json", ".xml"],
    "Others": []
}


def organize_files(directory):
    """Organizes files in the given directory based on their file type."""

    if not os.path.isdir(directory):
        print(f"Error: {directory} is not a valid directory.")
        return

    # Create category folders
    for category in FILE_CATEGORIES:
        folder_path = os.path.join(directory, category)
        os.makedirs(folder_path, exist_ok=True)

    # Move files into respective folders
    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)

        # Skip directories
        if os.path.isdir(file_path):
            continue

        file_moved = False

        for category, extensions in FILE_CATEGORIES.items():
            if any(filename.lower().endswith(ext) for ext in extensions):
                destination = os.path.join(directory, category, filename)

                # Avoid moving if already in the destination
                if file_path != destination:
                    shutil.move(file_path, destination)
                    print(f"Moved: {filename} -> {category}")

                file_moved = True
                break

        # Move unknown files to Others folder
        if not file_moved:
            destination = os.path.join(directory, "Others", filename)

            if file_path != destination:
                shutil.move(file_path, destination)
                print(f"Moved: {filename} -> Others")

    print("\nFiles organized successfully!")


# Ask user for the folder to organize
directory_to_organize = input("Enter the directory path to organize: ")
organize_files(directory_to_organize)