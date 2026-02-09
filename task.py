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

def get_next_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def add_task(description):
    if not description.strip():
        print("❌ Error: Task description cannot be empty")
        return

    tasks = load_tasks()
    task_id = get_next_id(tasks)
    timestamp = now_iso()

    task = {
        "id": task_id,
        "description": description,
        "status": "todo",
        "createdAt": timestamp,
        "updatedAt": timestamp
    }

    tasks.append(task)
    save_tasks(tasks)

    print(f"✅ Task added (id={task_id})")

def list_tasks(filter_status=None):
    tasks = load_tasks()

    if filter_status:
        tasks = [t for t in tasks if t["status"] == filter_status]

    if not tasks:
        print("📭 No tasks found")
        return

    for task in tasks:
        print(f"[{task['id']}] {task['description']}")
        print(f"    Status : {task['status']}")
        print(f"    Created: {task['createdAt']}")
        print(f"    Updated: {task['updatedAt']}\n")

def update_status(task_id, new_status):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = new_status
            task["updatedAt"] = now_iso()
            save_tasks(tasks)
            print(f"✅ Task {task_id} marked as {new_status}")
            return

    print(f"❌ Task with id={task_id} not found")

def update_task(task_id, new_description):
    if not new_description.strip():
        print("❌ Error: Description cannot be empty")
        return

    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["description"] = new_description
            task["updatedAt"] = now_iso()
            save_tasks(tasks)
            print(f"✅ Task {task_id} updated")
            return

    print(f"❌ Task with id={task_id} not found")


def delete_task(task_id):
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]

    if len(new_tasks) == len(tasks):
        print(f"❌ Task with id={task_id} not found")
        return

    save_tasks(new_tasks)
    print(f"🗑️ Task {task_id} deleted")

def main():
    args = sys.argv[1:]

    if not args:
        print("Usage: task <command> [arguments]")
        return

    command = args[0]

    if command == "add":
        if len(args) < 2:
            print("❌ Error: Missing task description")
            return
        description = " ".join(args[1:])
        add_task(description)
        
    elif command == "list":
        if len(args) == 2:
            list_tasks(args[1])
        else:
            list_tasks()
            
    elif command == "mark-in-progress":
        if len(args) != 2 or not args[1].isdigit():
            print("❌ Usage: task mark-in-progress <id>")
            return
        update_status(int(args[1]), "in-progress")

    elif command == "mark-done":
        if len(args) != 2 or not args[1].isdigit():
            print("❌ Usage: task mark-done <id>")
            return
        update_status(int(args[1]), "done")
    
    elif command == "update":
        if len(args) < 3 or not args[1].isdigit():
            print("❌ Usage: task update <id> <new description>")
            return
        task_id = int(args[1])
        new_description = " ".join(args[2:])
        update_task(task_id, new_description)

    elif command == "delete":
        if len(args) != 2 or not args[1].isdigit():
            print("❌ Usage: task deletepython task.py mark-in-progress 1 <id>")
            return
        delete_task(int(args[1]))
        
    else:
        print(f"Unknown command: {command}")

if __name__ == "__main__":
    main()
