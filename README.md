# Automated Folder Backup Scheduler

This is a simple Python script that automatically copies a folder into a backup directory every day at a scheduled time.  
By default, it copies the contents of `/home/subash/Documents/` into `/home/subash/Documents/try/` and organizes them by date.

## Features
- Automatically creates daily backups of a source folder.
- Runs at a fixed scheduled time every day.
- Saves backups into date-based subdirectories.
- Lightweight and easy to configure.

## Requirements
- Python 3.8+
- Required Python libraries: `schedule`

Install dependencies:
```bash
pip install -r requirements.txt

Run the script
```bash
python main.py