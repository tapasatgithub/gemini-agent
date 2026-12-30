from tools.system_tools import get_current_time, save_note, list_notes
from tools.json_tools import read_json_file, add_json_user
from tools.db_tools import query_sqlite

ALL_TOOLS = [
    get_current_time,
    save_note,
    list_notes,
    read_json_file,
    add_json_user,
    query_sqlite,
]
