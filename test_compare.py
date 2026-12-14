
from compare import compare_json


def test_no_changes():
    old = {"name": "VYRO"}
    new = {"name": "VYRO"}

    assert compare_json(old, new) == []


def test_field_added():
    old = {"name": "VYRO"}
    new = {"name": "VYRO", "version": 1}

    changes = compare_json(old, new)

    assert changes[0]["type"] == "FIELD_ADDED"


def test_field_removed():
    old = {"name": "VYRO", "version": 1}
    new = {"name": "VYRO"}

    changes = compare_json(old, new)

    assert changes[0]["type"] == "FIELD_REMOVED"


def test_type_changed():
    old = {"active": True}
    new = {"active": "yes"}

    changes = compare_json(old, new)

    assert changes[0]["type"] == "TYPE_CHANGED"


def test_value_changed():
    old = {"name": "VYRO"}
    new = {"name": "VYRO Platform"}

    changes = compare_json(old, new)

    assert changes[0]["type"] == "VALUE_CHANGED"


def test_nested_field_added():
    old = {
        "user": {
            "name": "Alex"
        }
    }

    new = {
        "user": {
            "name": "Alex",
            "email": "alex@example.com"
        }
    }

    changes = compare_json(old, new)

    assert changes[0]["field"] == "user.email"
    assert changes[0]["type"] == "FIELD_ADDED"


def test_list_items_added():
    old = {"items": [1, 2]}
    new = {"items": [1, 2, 3]}

    changes = compare_json(old, new)

    assert any(
        change["type"] == "LIST_ITEMS_ADDED"
        for change in changes
    )


def test_list_items_removed():
    old = {"items": [1, 2, 3]}
    new = {"items": [1, 2]}

    changes = compare_json(old, new)

    assert any(
        change["type"] == "LIST_ITEMS_REMOVED"
        for change in changes
    )


def test_empty_objects():
    assert compare_json({}, {}) == []


def test_multiple_changes():
    old = {
        "name": "VYRO",
        "version": 1
    }

    new = {
        "name": "VYRO Platform",
        "active": True
    }

    changes = compare_json(old, new)

    assert len(changes) == 3
