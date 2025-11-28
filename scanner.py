import os
from typing import List, Dict

def scan_directory(directory_path: str, suspicious_filenames: List[str], suspicious_extensions: List[str]) -> List[Dict[str, str]]:
    """
    Scans the given directory for suspicious files.

    :param directory_path: The path to the directory
    :param suspicious_filenames: List of suspicious file names
    :param suspicious_extensions: List of suspicious extensions
    :return: List of file details
    """
    files_details: List[Dict[str, str]] = []

    try:
        for root, _, files in os.walk(directory_path):
            for file in files:
                file_path: str = os.path.join(root, file)
                file_extension: str = os.path.splitext(file)[1].lower().strip('.')

                file_info: Dict[str, str] = {
                    "name": file,
                    "path": file_path,
                    "extension": file_extension,
                    "size": str(os.path.getsize(file_path)),
                    "suspicious": str(file in suspicious_filenames or file_extension in suspicious_extensions)
                }

                files_details.append(file_info)

        return files_details

    except Exception as e:
        print(f"Error scanning directory: {e}")
        return []
