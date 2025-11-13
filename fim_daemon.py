import time
import json
import hashlib
import os

def calculate_hash(file_path):
    sha = hashlib.sha256()
    with open(file_path, "rb") as f:
        sha.update(f.read())
    return sha.hexdigest()

def monitor_changes():
    with open("baseline.json", "r") as f:
        baseline = json.load(f)

    print("Monitoring started...")

    while True:
        for file_path, old_hash in baseline.items():
            if os.path.exists(file_path):
                new_hash = calculate_hash(file_path)
                if new_hash != old_hash:
                    print(f"[ALERT] File changed: {file_path}")
                    baseline[file_path] = new_hash
            else:
                print(f"[ALERT] File deleted: {file_path}")

        time.sleep(5)

if __name__ == "__main__":
    monitor_changes()
