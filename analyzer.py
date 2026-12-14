
def analyze_changes(changes):
    report = []

    for change in changes:
        change_type = change["type"]

        if change_type in ["FIELD_REMOVED", "TYPE_CHANGED"]:
            severity = "HIGH"
            message = "Potentially breaking change detected."

        elif change_type in ["FIELD_ADDED"]:
            severity = "LOW"
            message = "New field added."

        elif change_type in ["VALUE_CHANGED"]:
            severity = "MEDIUM"
            message = "Existing field value changed."

        elif change_type in ["LIST_ITEMS_REMOVED"]:
            severity = "HIGH"
            message = "List items were removed."

        elif change_type in ["LIST_ITEMS_ADDED"]:
            severity = "LOW"
            message = "New list items added."

        else:
            severity = "MEDIUM"
            message = "Change detected."

        report.append({
            "field": change["field"],
            "type": change_type,
            "severity": severity,
            "message": message
        })

    return report
