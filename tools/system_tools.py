import os
from datetime import datetime
from langchain.tools import tool

@tool
def get_current_time() -> str:
    """Returns the current local date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@tool
def save_note(filename: str, content: str) -> str:
    """Saves text content to a local file inside the ./notes folder."""
    os.makedirs("notes", exist_ok=True)
    safe_name = os.path.basename(filename)
    path = os.path.join("notes", safe_name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return f"Saved note to {path}"

@tool
def list_notes() -> str:
    """Lists all files currently saved in the ./notes folder."""
    if not os.path.exists("notes"):
        return "No notes folder found yet."
    files = os.listdir("notes")
    return ", ".join(files) if files else "The notes folder is empty."
