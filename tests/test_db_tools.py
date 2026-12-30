import json
import os
import sqlite3
from pydantic import Field
from langchain.tools import tool

@tool
def query_sqlite(
    db_path: str = Field(description="Path to the local SQLite database file, e.g. 'data.db'"),
    sql_query: str = Field(
        description="A read-only SQL SELECT statement. Query sqlite_master first if table names are unknown."
    ),
) -> str:
    """Executes a read-only SELECT query on a local SQLite database (returns up to 50 rows).
    Use 'SELECT name FROM sqlite_master WHERE type=\"table\";' first if you do not know the table names.
    """
    if not sql_query.strip().upper().startswith("SELECT"):
        return "Error: Only SELECT queries are allowed. Rewrite as a SELECT statement."
    if not os.path.exists(db_path):
        return f"Error: Database not found at '{db_path}'. Verify the filename."

    try:
        with sqlite3.connect(db_path) as conn:
            cursor = conn.execute(sql_query)
            rows = cursor.fetchall()
            cols = [desc[0] for desc in cursor.description] if cursor.description else []
        return json.dumps({"columns": cols, "rows": rows[:50]}, indent=2)
    except sqlite3.Error as e:
        return f"SQLite Error: {e}. Check table/column names using sqlite_master and try again."
