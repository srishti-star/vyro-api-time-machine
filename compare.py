
def compare_json(old, new, path=""):
    changes = []

    if type(old) != type(new):
        changes.append({
            "type": "TYPE_CHANGED",
            "field": path,
            "old": type(old).__name__,
            "new": type(new).__name__
        })
        return changes

    if isinstance(old, dict):
        old_keys = set(old.keys())
        new_keys = set(new.keys())

        for key in sorted(old_keys - new_keys):
            changes.append({
                "type": "FIELD_REMOVED",
                "field": f"{path}.{key}".strip(".")
            })

        for key in sorted(new_keys - old_keys):
            changes.append({
                "type": "FIELD_ADDED",
                "field": f"{path}.{key}".strip(".")
            })

        for key in sorted(old_keys & new_keys):
            new_path = f"{path}.{key}".strip(".")
            changes.extend(
                compare_json(old[key], new[key], new_path)
            )

    elif isinstance(old, list):
        for i, (old_item, new_item) in enumerate(zip(old, new)):
            changes.extend(
                compare_json(old_item, new_item, f"{path}[{i}]")
            )

        if len(old) > len(new):
            changes.append({
                "type": "LIST_ITEMS_REMOVED",
                "field": path
            })
        elif len(new) > len(old):
            changes.append({
                "type": "LIST_ITEMS_ADDED",
                "field": path
            })

    elif old != new:
        changes.append({
            "type": "VALUE_CHANGED",
            "field": path,
            "old": old,
            "new": new
        })

    return changes


old_response = {
    "id": 1,
    "user": {
        "name": "Alex",
        "email": "alex@example.com"
    },
    "active": True
}

new_response = {
    "id": 1,
    "user": {
        "name": "Alexander",
        "phone": "1234567890"
    },
    "active": "yes"
}

results = compare_json(old_response, new_response)

for change in results:
    print(change)
