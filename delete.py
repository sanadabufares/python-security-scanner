import os
from typing import List, Dict

def delete_suspicious_files(files_details: List[Dict[str, str]], directory_path: str) -> None:
    """
    Deletes suspicious files from the system after user confirmation.

    :param files_details: List of scanned files (each file is a dict with 'name', 'path', and optional 'is_suspicious')
    :param directory_path: Directory path where files are located
    :return: None
    """
    suspicious_files: List[Dict[str, str]] = [file for file in files_details if file.get('is_suspicious', False)]

    if not suspicious_files:
        print("No suspicious files found to delete.")
        return

    print("The following suspicious files were found:")
    for file in suspicious_files:
        print(f"- {file['path']}")

    confirm: str = input("Do you want to delete all these files? (yes/no): ").strip().lower()
    if confirm != 'yes':
        print("File deletion canceled.")
        return

    for file in suspicious_files:
        file_path: str = os.path.join(directory_path, file['name'])
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                print(f"Deleted: {file_path}")
            else:
                print(f"File not found: {file_path}")
        except PermissionError:
            print(f"Permission denied: {file_path}")
        except Exception as e:
            print(f"Error deleting {file_path}: {e}")
