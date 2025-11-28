from typing import List, Dict

def mark_safe(files_details: List[Dict[str, str]], file_name: str) -> List[Dict[str, str]]:
    """
    Removes a file from the suspicious list.

    :param files_details: List of scanned files
    :param file_name: File name to mark as safe
    :return: Updated file list
    """
    for file in files_details:
        if file.get("name") == file_name:
            file["suspicious"] = False
            break
    return files_details
