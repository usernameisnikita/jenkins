# fim_daemon.py
import time
import json
import hashlib
import os
import argparse

def calculate_hash(file_path):
    sha = hashlib.sha256()
    with open(file_path, "rb") as f:
        sha.update(f.read())
    return sha.hexdigest()

def load_baseline():
    if not os.path.exists("baseline.json"):
        return {}
    with open("baseline.json", "r") as f:
        return json.load(f)

def save_baseline(baseline):
    with open("baseline.json", "w") as f:
        json.dump(baseline, f, indent=4)

def check_once(baseline):
    changed = False
    for root, dirs, files in os.walk("tests"):
        for file in files:
            path = os.path.join(root, file)
            new_hash = calculate_hash(path)
            if path not in baseline or baseline[path] != new_hash:
                print(f"[ALERT] Changed or New: {path}")
                baseline[path] = new_hash
                changed = True
    # also detect deletions
    removed = [p for p in list(baseline.keys()) if not os.path.exists(p)]
    for p in removed:
        print(f"[ALERT] Deleted: {p}")
        baseline.pop(p, None)
        changed = True
    save_baseline(baseline)
    return changed

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--once", action="store_true", help="Run a single scan and exit")
    parser.add_argument("--loops", type=int, default=0, help="Run N loops then exit (0 = infinite)")
    parser.add_argument("--interval", type=int, default=2, help="Seconds between scans")
    args = parser.parse_args()

    baseline = load_baseline()
    if args.once:
        print("Running one-time FIM scan (Jenkins mode).")
        check_once(baseline)
        print("One-time scan complete. Exiting.")
        return

    if args.loops > 0:
        print(f"Running {args.loops} loop(s) of FIM scan.")
        for i in range(args.loops):
            print(f"Loop {i+1}/{args.loops}")
            check_once(baseline)
            time.sleep(args.interval)
        print("Looped scans complete. Exiting.")
        return

    # default: continuous mode
    print("Monitoring started (continuous mode). Press Ctrl+C to stop.")
    while True:
        check_once(baseline)
        time.sleep(args.interval)

if __name__ == "__main__":
    main()
