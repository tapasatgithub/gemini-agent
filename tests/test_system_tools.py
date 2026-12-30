from datetime import datetime
from tools.system_tools import get_current_time, save_note, list_notes


def test_get_current_time():
    result = get_current_time.invoke({})
    parsed = datetime.strptime(result, "%Y-%m-%d %H:%M:%S")
    assert isinstance(parsed, datetime)


def test_save_and_list_notes(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    assert list_notes.invoke({}) == "No notes folder found yet."

    save_msg = save_note.invoke({"filename": "todo.txt", "content": "Buy milk"})
    assert "todo.txt" in save_msg
    assert "todo.txt" in list_notes.invoke({})


def test_save_note_prevents_path_traversal(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    save_note.invoke({"filename": "../outside.txt", "content": "Safe check"})
    assert (tmp_path / "notes" / "outside.txt").exists()
    assert not (tmp_path / "outside.txt").exists()
