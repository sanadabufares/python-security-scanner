# Python Security Scanner

A simple and effective Python tool for scanning folders, detecting suspicious files, analyzing file contents, and generating security logs.  
The project is designed for learning malware detection basics, Python scripting, automation, and file-system operations.

## Features
- Detects suspicious filenames based on predefined rules
- Identifies dangerous or unusual file extensions
- Scans inside files for malicious keywords
- Generates log files with full details and timestamps
- Supports marking files as safe
- Provides scan statistics (total files, suspicious files, etc.)
- Clean and simple command-line interface

## Installation

### 1. Clone the repository
git clone https://github.com/sanadabufares/python-security-scanner.git

cd python-security-scanner



### 2. (Optional) Create a virtual environment
python -m venv venv
venv\Scripts\activate # Windows
source venv/bin/activate # macOS/Linux


### 3. Run the program
python main.py


## Usage

After running the app, you will see a menu:

1. Scan a folder  
2. Show suspicious files  
3. Mark files as safe  
4. Delete suspicious files  
5. View logs  
6. View statistics  
7. Exit  

Choose an option by typing its number.

## Project Structure
finalProject/
main.py
scanner.py
suspicious.py
safe.py
logger.py
stats.py
delete.py
suspicious_file_names.txt
suspicious_file_types.txt
suspicious_files_*.log
test_project.py
.gitignore
pycache/



## Log Files

Each scan creates a log file such as:
suspicious_files_1740219410.log


Each log includes:
- File path  
- Reason for detection  
- Timestamp  
















