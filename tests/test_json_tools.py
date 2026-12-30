import json
from tools.json_tools import read_json_file, add_json_user


def test_read_json_file_missing(tmp_path):
    missing = str(tmp_path / "missing.json")
    assert "File not found" in read_json_file.invoke({"filepath": missing})


def test_add_and_read_json_user(tmp_path):
    users_file = str(tmp_path / "users.json")

    res1 = add_json_user.invoke({
        "filepath": users_file,
        "name": "Alice",
        "role": "Engineer",
        "department": "AI",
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


def test_read_json_file_truncates_large_output(tmp_path):
    large_file = tmp_path / "large.json"
    large_file.write_text(json.dumps([{"text": "x" * 500} for _ in range(20)]), encoding="utf-8")

    output = read_json_file.invoke({"filepath": str(large_file)})
    assert len(output) == 4000
