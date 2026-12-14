from analyzer import analyze_changes

test_changes = [
    {"type": "FIELD_REMOVED", "field": "email"},
    {"type": "FIELD_ADDED", "field": "phone"},
    {"type": "TYPE_CHANGED", "field": "active"},
    {"type": "VALUE_CHANGED", "field": "name"}
]

report = analyze_changes(test_changes)

for item in report:
    print("-------------------------")
    print("Field:", item["field"])
    print("Change:", item["type"])
    print("Severity:", item["severity"])
    print("Details:", item["message"])