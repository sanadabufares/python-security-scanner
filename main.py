import os
from scanner import scan_directory
from logger import log_suspicious_files
from stats import show_scan_statistics
from safe import mark_safe
from suspicious import get_suspicious_filenames, get_suspicious_extensions, is_suspicious
from delete import delete_suspicious_files

def main():
    files_details = []
    directory_path = ""
    suspicious_filenames = get_suspicious_filenames()
    suspicious_extensions = get_suspicious_extensions()

    while True:
        print("\n1. Scan directory")
        print("2. Log suspicious files")
        print("3. Mark file as safe")
        print("4. Show scan statistics")
        print("5. Delete suspicious files")
        print("6. Exit")
        choice = input("Choose an option (1-6): ")

        if choice == '1':
            directory_path = input("Enter the directory path to scan: ")
            if os.path.isdir(directory_path):
                files_details = scan_directory(directory_path, suspicious_filenames, suspicious_extensions)
                print(f"Scanned {len(files_details)} files in {directory_path}")
            else:
                print("Invalid directory path. Please try again.")

        elif choice == '2':
            if files_details:
                log_suspicious_files(files_details, directory_path)
            else:
                print("You need to scan a directory first.")

        elif choice == '3':
            if files_details:
                file_name = input("Enter the file name to mark as safe: ")
                files_details = mark_safe(files_details, file_name)
                print(f"File {file_name} is now marked as safe.")
            else:
                print("You need to scan a directory first.")

        elif choice == '4':
            if files_details:
                show_scan_statistics(files_details)
            else:
                print("You need to scan a directory first.")

        elif choice == '5':
            if files_details:
                delete_suspicious_files(files_details, directory_path)
            else:
                print("You need to scan a directory first.")

        elif choice == '6':
            print("Exiting system. Goodbye!")
            break

        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
