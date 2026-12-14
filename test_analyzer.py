
from analyzer import analyze_changes


def test_field_removed():
    changes = [
        {"type": "FIELD_REMOVED", "field": "email"}
    ]

    report = analyze_changes(changes)

    assert report[0]["severity"] == "HIGH"


def test_field_added():
    changes = [
        {"type": "FIELD_ADDED", "field": "phone"}
    ]

    report = analyze_changes(changes)

    assert report[0]["severity"] == "LOW"


def test_type_changed():
    changes = [
        {"type": "TYPE_CHANGED", "field": "active"}
    ]

    report = analyze_changes(changes)

    assert report[0]["severity"] == "HIGH"


def test_value_changed():
    changes = [
        {"type": "VALUE_CHANGED", "field": "name"}
    ]

    report = analyze_changes(changes)

    assert report[0]["severity"] == "MEDIUM"


def test_empty_changes():
    report = analyze_changes([])

    assert report == []
