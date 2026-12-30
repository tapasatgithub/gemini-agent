# Gemini Agent (LangChain + Google Gemini)

A modular, CLI-based AI task-execution agent built with **Python**, **LangChain**, **LangGraph**, and **Google Gemini** (`langchain-google-genai`). It includes persistent session memory and custom tools for managing local notes, reading/updating JSON records, and running read-only SQLite queries.

---

## Project Structure

```text
gemini-agent/
├── .github/
│   └── workflows/
│       └── tests.yml        # GitHub Actions CI pipeline for pytest
├── tests/
│   ├── test_db_tools.py     # Unit tests for SQLite tools
│   ├── test_json_tools.py   # Unit tests for JSON tools
│   └── test_system_tools.py # Unit tests for time and note tools
├── tools/
│   ├── __init__.py          # Exports ALL_TOOLS bundle
│   ├── db_tools.py          # Read-only SQLite query tool
│   ├── json_tools.py        # JSON file reader & user record appender
│   └── system_tools.py      # Local clock & ./notes file management
├── .env.example             # Environment variable template
├── .gitignore               # Git ignore rules
├── agent.py                 # LLM, InMemorySaver checkpointer, and agent factory
└── main.py                  # Interactive CLI entry point
```

---

## Architecture Overview

1. **CLI Layer (`main.py`):** Loads environment variables, initializes the agent, and manages the interactive terminal loop under a persistent `thread_id` (`session-1`).
2. **Agent Layer (`agent.py`):** Configures `ChatGoogleGenerativeAI` (`gemini-3.5-flash-lite`), attaches LangGraph's `InMemorySaver` for multi-turn conversation memory, and binds all registered tools.
3. **Tool Layer (`tools/`):** Isolates each tool domain into small, independently testable modules exposed through `ALL_TOOLS` in `tools/__init__.py`.

### Available Tools

| Tool | Module | Description |
| :--- | :--- | :--- |
| `get_current_time` | `system_tools.py` | Returns the current local date and time (`YYYY-MM-DD HH:MM:SS`). |
| `save_note` | `system_tools.py` | Saves text files safely inside the `./notes` directory. |
| `list_notes` | `system_tools.py` | Lists all files currently stored in `./notes`. |
| `read_json_file` | `json_tools.py` | Reads and formats local JSON files (truncated at 4,000 characters). |
| `add_json_user` | `json_tools.py` | Appends a new user record with an auto-incremented `id` to a JSON list. |
| `query_sqlite` | `db_tools.py` | Executes read-only `SELECT` queries against a local SQLite database (up to 50 rows). |

---

## Setup Instructions

### 1. Clone and create a virtual environment

```bash
git clone <your-repo-url>
cd gemini-agent

python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install langchain langchain-google-genai langgraph python-dotenv pytest
```

### 3. Configure environment variables

Copy `.env.example` to `.env` and add your API key from [Google AI Studio](https://google.com):

```bash
# Windows:
copy .env.example .env
# macOS / Linux:
cp .env.example .env
```

Edit `.env`:
```env
GOOGLE_API_KEY=your_actual_api_key_here
```

---

## Usage

### Run the CLI Agent

```bash
python main.py
```

#### Example Prompts
* **Notes:** `"Save a note called meeting.txt summarizing our Q1 API migration goals."`
* **JSON Data:** `"Add a new user named Priya Sharma as a Backend Engineer in Engineering to users.json, then show me the file."`
* **SQLite Database:** `"Query data.db and list the top 10 active records from the orders table."`
* **Memory:** `"What was the name of the user I just asked you to add?"`

Type `exit` or `quit` to end the session.

---

## Running Tests

The test suite uses `pytest` and isolated `tmp_path` directories, so no API key or live database is required:

```bash
python -m pytest -v
```

Tests run automatically via **GitHub Actions** (`.github/workflows/tests.yml`) on every push and pull request to `main` or `master`.
