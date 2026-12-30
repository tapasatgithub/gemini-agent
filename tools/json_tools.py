import json
import os
from langchain.tools import tool

@tool
def read_json_file(filepath: str) -> str:
    """Reads and returns formatted contents from a local JSON file."""
    if not os.path.exists(filepath):
        return f"File not found: {filepath}"
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    return json.dumps(data, indent=2)[:4000]

@tool
def add_json_user(filepath: str, name: str, role: str, department: str, active: bool = True) -> str:
    """Appends a new user record with an auto-incremented ID to a JSON list file."""
    users = []
    if os.path.exists(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            users = json.load(f)

    next_id = max((u.get("id", 0) for u in users), default=0) + 1
    new_user = {
        "id": next_id,
        "name": name,
        "role": role,
        "department": department,
        "active": active,
    }
    users.append(new_user)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=2)
    return f"Added user: {json.dumps(new_user)}"
