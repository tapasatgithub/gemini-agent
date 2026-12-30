import json
import os
from typing import Literal
from pydantic import Field
from langchain.tools import tool

Department = Literal["Engineering", "Data", "Product", "Operations"]

@tool
def read_json_file(
    filepath: str = Field(description="Path to the local JSON file, e.g. 'users.json'"),
) -> str:
    """Reads and returns formatted contents from a local JSON file (truncated at 4,000 characters)."""
    if not os.path.exists(filepath):
        return f"Error: File not found at '{filepath}'. Check the filename and try again."

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        return f"Error: Invalid JSON format in '{filepath}' (line {e.lineno}): {e.msg}"

    return json.dumps(data, indent=2)[:4000]

@tool
def add_json_user(
    filepath: str = Field(description="Path to the JSON user list file, e.g. 'users.json'"),
    name: str = Field(description="Full name of the user"),
    role: str = Field(description="Job title, e.g. 'Backend Engineer'"),
    department: Department = Field(description="Company department (Engineering, Data, Product, or Operations)"),
    active: bool = Field(default=True, description="Whether the user account is currently active"),
) -> str:
    """Appends a new user record with an auto-incremented ID to a JSON list file."""
    users = []
    if os.path.exists(filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                users = json.load(f)
        except json.JSONDecodeError as e:
            return f"Error: Cannot append user because '{filepath}' contains invalid JSON: {e.msg}"

        if not isinstance(users, list):
            return f"Error: Expected a JSON list in '{filepath}', but found {type(users).__name__}."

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
