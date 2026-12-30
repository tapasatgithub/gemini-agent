import json
import pytest
from pydantic import ValidationError
from tools.json_tools import read_json_file, add_json_user

def test_read_json_file_missing(tmp_path):
    missing = str(tmp_path / "missing.json")
    assert "Error: File not found" in read_json_file.invoke({"filepath": missing})

def test_read_json_file_invalid_json(tmp_path):
    broken = tmp_path / "broken.json"
    broken.write_text("{bad json", encoding="utf-8")

    result = read_json_file.invoke({"filepath": str(broken)})
    assert "Error: Invalid JSON format" in result

def test_add_and_read_json_user(tmp_path):
    users_file = str(tmp_path / "users.json")

    res1 = add_json_user.invoke({
        "filepath": users_file,
        "name": "Alice",
        "role": "Engineer",
        "department": "Engineering",
    })
    assert '"id": 1' in res1

    res2 = add_json_user.invoke({
        "filepath": users_file,
        "name": "Bob",
        "role": "Analyst",
        "department": "Data",
        "active": False,
    })
    assert '"id": 2' in res2

    raw = read_json_file.invoke({"filepath": users_file})
    data = json.loads(raw)
    assert len(data) == 2
    assert data[1]["active"] is False

def test_add_json_user_rejects_invalid_department(tmp_path):
    users_file = str(tmp_path / "users.json")
    with pytest.raises(ValidationError):
        add_json_user.invoke({
            "filepath": users_file,
            "name": "Charlie",
            "role": "Manager",
            "department": "InvalidDept",
        })

def test_add_json_user_rejects_non_list_json(tmp_path):
    dict_file = tmp_path / "not_a_list.json"
    dict_file.write_text('{"key": "value"}', encoding="utf-8")

    result = add_json_user.invoke({
        "filepath": str(dict_file),
        "name": "Alice",
        "role": "Engineer",
        "department": "Engineering",
    })
    assert "Error: Expected a JSON list" in result

def test_read_json_file_truncates_large_output(tmp_path):
    large_file = tmp_path / "large.json"
    large_file.write_text(json.dumps([{"text": "x" * 500} for _ in range(20)]), encoding="utf-8")

    output = read_json_file.invoke({"filepath": str(large_file)})
    assert len(output) == 4000
