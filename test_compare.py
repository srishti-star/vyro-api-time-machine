from compare import compare_json


def test_no_changes():
    old = {"id": 1, "name": "Alex"}
    new = {"id": 1, "name": "Alex"}

    assert compare_json(old, new) == []


def test_field_added():
    old = {"id": 1}
    new = {"id": 1, "name": "Alex"}

    changes = compare_json(old, new)

    assert any(change["type"] == "FIELD_ADDED" for change in changes)


def test_field_removed():
    old = {"id": 1, "name": "Alex"}
    new = {"id": 1}

    changes = compare_json(old, new)

    assert any(change["type"] == "FIELD_REMOVED" for change in changes)


def test_type_changed():
    old = {"active": True}
    new = {"active": "yes"}

    changes = compare_json(old, new)

    assert any(change["type"] == "TYPE_CHANGED" for change in changes)


def test_value_changed():
    old = {"name": "Alex"}
    new = {"name": "Alexander"}

    changes = compare_json(old, new)

    assert any(change["type"] == "VALUE_CHANGED" for change in changes)