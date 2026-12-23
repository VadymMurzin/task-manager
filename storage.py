import json
from pathlib import Path


FILE_PATH = Path(__file__).resolve().parent / "tasks.json"


def save_tasks(tasks):
    """Save tasks to a JSON file."""
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)


def load_tasks():
    """Load tasks from a JSON file."""
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            tasks = json.load(file)
            return tasks
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as err:
        raise ValueError("Task data file contains invalid JSON.") from err