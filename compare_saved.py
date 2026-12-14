
import json
from pathlib import Path
from compare import compare_json

old_file = Path("snapshots/post_1.json")
new_file = Path("snapshots/post_1_updated.json")

with open(old_file, "r") as file:
    old_snapshot = json.load(file)

with open(new_file, "r") as file:
    new_snapshot = json.load(file)

old_response = old_snapshot["response"]
new_response = new_snapshot["response"]

changes = compare_json(old_response, new_response)

if changes:
    print("API CHANGES DETECTED!")

    for change in changes:
        print(change)
else:
    print("No changes detected.")
