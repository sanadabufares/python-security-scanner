import time ,os
from typing import List, Dict
from suspicious import is_suspicious

def log_suspicious_files(files_details: List[Dict[str, str]], directory_path: str) -> None:
    """
    Logs suspicious files to a .log file with a timestamp.

    :param files_details: List of file details to check
    :param directory_path: Directory path for logging
    :return: None
    """
    timestamp: int = int(time.time())
    log_file_name: str = f"suspicious_files_{timestamp}.log"
    log_file_path: str = os.path.join(directory_path, log_file_name)

    with open(log_file_path, "w") as log_file:
        for file in files_details:
            if is_suspicious(file):
                log_file.write(f"Name: {file['name']}, Extension: {file['extension']}, Size: {file['size']} bytes\n")
                print(f"Logged suspicious file: {file['name']}")

    print(f"Logged suspicious files to {log_file_path}")
