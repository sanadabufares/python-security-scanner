from typing import List, Dict
from suspicious import is_suspicious

def show_scan_statistics(files_details: List[Dict[str, str]]) -> None:
    """
    Shows statistical data about scanned files.

    :param files_details: List of scanned files
    :return: None
    """
    total_files: int = len(files_details)
    suspicious_files: int = len([file for file in files_details if is_suspicious(file)])
    unique_extensions: set = set(file["extension"] for file in files_details)
    largest_file: Dict[str, str] = max(files_details, key=lambda file: int(file["size"]), default=None)
    smallest_file: Dict[str, str] = min(files_details, key=lambda file: int(file["size"]), default=None)

    print(f"Total files: {total_files}")
    print(f"Suspicious files: {suspicious_files}")
    print(f"Unique extensions: {len(unique_extensions)}")
    if largest_file:
        print(f"Largest file: {largest_file['name']} ({largest_file['size']} bytes)")
    if smallest_file:
        print(f"Smallest file: {smallest_file['name']} ({smallest_file['size']} bytes)")
