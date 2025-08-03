
import os
import shutil

EXTENSIONS_MAP = {
    "PDFs": [".pdf"],
    "Images": [".jpg", ".jpeg", ".png"],
    "Music": [".mp3"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Documents": [".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],
    "TextFiles": [".txt"]
}

def get_destination_folder(filename):
    ext = os.path.splitext(filename)[1].lower()
    for folder, extensions in EXTENSIONS_MAP.items():
        if ext in extensions:
            return folder
    return "Others"

def sort_files(folder_path):
    for file in os.listdir(folder_path):
        full_path = os.path.join(folder_path, file)
        
        if os.path.isfile(full_path):
            destination_folder = get_destination_folder(file)
            destination_path = os.path.join(folder_path, destination_folder)
            
            os.makedirs(destination_path, exist_ok=True)
            shutil.move(full_path, destination_path)
            print(f"Moved: {file} to {destination_folder}")
            
if __name__ == "__main__":
    folder = input("Enter the folder path or leave blank: ").strip()
    folder = folder or os.getcwd()  # Use current directory if no input
    
    if not os.path.isdir(folder):
        print("Invalid directory. Please check the path.")
    else:
        sort_files(folder)
        print("File sorting completed.")
