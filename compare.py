
import json
from pathlib import Path


def compare_snapshots(old_data, new_data):

    old_fields = set(old_data.keys())
    new_fields = set(new_data.keys())

    added = new_fields - old_fields
    removed = old_fields - new_fields

    return {
        "added_fields": list(added),
        "removed_fields": list(removed)
    }


old_snapshot = {
    "id": 1,
    "name": "Alex",
    "email": "alex@example.com"
}

new_snapshot = {
    "id": 1,
    "name": "Alex",
    "phone": "1234567890"
}

result = compare_snapshots(old_snapshot, new_snapshot)

print("Added fields:", result["added_fields"])
print("Removed fields:", result["removed_fields"])
