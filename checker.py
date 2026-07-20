import hashlib
import os
import json
import argparse
from datetime import datetime

RED = "\033[91m"
GREEN = "\033[92m"
RESET = "\033[0m"

def hash_file(path):
    with open(path, "rb") as file:
        hash_bytes = file.read()
        return hashlib.sha256(hash_bytes).hexdigest()
    
def scan_directory(folder):
    hashes = {}
    for root, dirs, files in os.walk(folder):
        for filename in files:
            filepath = os.path.join(root, filename)
            hashes[filepath] = hash_file(filepath)
    return hashes

def load_baseline():
    with open("baseline.json","r") as f:
        return json.load(f)

def compare_scans(old, new):
    modified = []
    new_files = []
    deleted = []

    for filepath in old:
        if filepath not in new:
            deleted.append(filepath)
        elif old[filepath] != new[filepath]:
            modified.append(filepath)

    for filepath in new:
        if filepath not in old:
            new_files.append(filepath)
    
    return modified, new_files, deleted

def log_result( modified, new_files, deleted):
    with open("log.txt", "a") as log:
        log.write(f"{datetime.now()} -Modified: {modified} -New: {new_files} -Deleted: {deleted}\n")

passer = argparse.ArgumentParser(description="File integrity checker")
passer.add_argument("--scan",action="store_true",help="form a new baseline")
passer.add_argument("--check",action="store_true",help="check files against baseline")
args = passer.parse_args()        

if args.scan:
    result =scan_directory("test_folder")
    with open("baseline.json","w") as f:
        json.dump(result , f,indent = 4)
    print("baseline saved")

elif args.check:
    baseline = load_baseline()
    current = scan_directory("test_folder")
    modified, new_files, deleted = compare_scans(baseline, current)

    print("Modified files:",modified)
    print("New files:", new_files)
    print("Deleted:", deleted)

    if modified or new_files or deleted:
        print(f"{RED} Changes detected!{RESET}")
    else:
        print(f"{GREEN}No changes detected.All files intact.{RESET}")

    log_result(modified, new_files, deleted)
        
else:
    print("Use --scan to create a baselibe, or --check to compare against it.")


    