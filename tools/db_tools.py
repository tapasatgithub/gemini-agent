import json
import os
import sqlite3
from langchain.tools import tool

@tool
def query_sqlite(db_path: str, sql_query: str) -> str:
    """Executes a read-only SELECT query on a local SQLite database."""
    if not sql_query.strip().upper().startswith("SELECT"):
        return "Error: Only SELECT queries are allowed."
    if not os.path.exists(db_path):
        return f"Database not found: {db_path}"
    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute(sql_query)
        rows = cursor.fetchall()
        cols = [desc[0] for desc in cursor.description] if cursor.description else []
    return json.dumps({"columns": cols, "rows": rows[:50]}, indent=2)
