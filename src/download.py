import requests
import os
import shutil

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
output_path = "data/raw/titanic.csv"
backup_path = "data/raw/titanic_backup.csv"

os.makedirs("data/raw", exist_ok=True)

try:
    print("Trying to download dataset...")
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    with open(output_path, "wb") as f:
        f.write(response.content)

    print("Dataset downloaded successfully.")

except Exception as e:
    print("Download failed. Using backup file...")
    
    if os.path.exists(backup_path):
        shutil.copy(backup_path, output_path)
        print("Backup dataset copied successfully.")
    else:
        print("No backup dataset found.")
        raise e