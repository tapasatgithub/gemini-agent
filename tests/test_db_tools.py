import json
import sqlite3
from tools.db_tools import query_sqlite

def test_query_sqlite_missing_db(tmp_path):
    missing_db = str(tmp_path / "nope.db")
    result = query_sqlite.invoke({"db_path": missing_db, "sql_query": "SELECT 1"})
    assert "Database not found" in result

def test_query_sqlite_blocks_write_queries(tmp_path):
    db_file = str(tmp_path / "test.db")
    result = query_sqlite.invoke({"db_path": db_file, "sql_query": "DROP TABLE users"})
    assert result == "Error: Only SELECT queries are allowed."

def test_query_sqlite_valid_select(tmp_path):
    db_file = str(tmp_path / "test.db")
    with sqlite3.connect(db_file) as conn:
        conn.execute("CREATE TABLE items (id INTEGER, name TEXT)")
        conn.execute("INSERT INTO items VALUES (1, 'Keyboard'), (2, 'Mouse')")

    raw = query_sqlite.invoke({"db_path": db_file, "sql_query": "SELECT id, name FROM items"})
    parsed = json.loads(raw)

    assert parsed["columns"] == ["id", "name"]
    assert parsed["rows"] == [[1, "Keyboard"], [2, "Mouse"]]
