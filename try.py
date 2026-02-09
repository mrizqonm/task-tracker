import sys
import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def now_iso():
    return datetime.now().isoformat(timespec="seconds")

if __name__ == "__main__":
    tasks = load_tasks()

    print("Tasks sebelum:")
    print(tasks)

    tasks.append({
        "id": 1,
        "description": "Test task",
        "status": "todo",
        "createdAt": now_iso(),
        "updatedAt": now_iso()
    })

    save_tasks(tasks)

    print("Tasks sesudah:")
    print(load_tasks())
