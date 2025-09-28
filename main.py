import os
import shutil
import datetime
import schedule
import time

source_dir = "/home/subash/Documents/"
destination_dir = "/home/subash/Documents/try/"

def copy_folder_to_directory(source, dest):
    today = datetime.date.today()
    base_dest_dir = os.path.join(dest, str(today))
    dest_dir = base_dest_dir
    counter = 1

    # If folder already exists, create a unique one with suffix
    while os.path.exists(dest_dir):
        dest_dir = f"{base_dest_dir}_{counter}"
        counter += 1

    try:
        shutil.copytree(source, dest_dir)
        print(f"Folder copied to: {dest_dir}")
    except Exception as e:
        print(f"Error during copy: {e}")


# Schedule the task daily at 06:25 AM
schedule.every().day.at("08:30").do(lambda: copy_folder_to_directory(source_dir, destination_dir))

print("Backup scheduler started. Waiting for 08:30...")

while True:
    schedule.run_pending()
    time.sleep(60)  # Check every 1 minute
