import os
import json
import hashlib

def calculate_hash(file_path):
    sha = hashlib.sha256()
    with open(file_path, "rb") as f:
        sha.update(f.read())
    return sha.hexdigest()

def create_baseline(directory):
    baseline = {}
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file not in ["baseline.json", "baseline.py", "fim_daemon.py"]:
                path = os.path.join(root, file)
                baseline[path] = calculate_hash(path)

    with open("baseline.json", "w") as f:
        json.dump(baseline, f, indent=4)

    print("Baseline created successfully!")

if __name__ == "__main__":
    create_baseline(".")
