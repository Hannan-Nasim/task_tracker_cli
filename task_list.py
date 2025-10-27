import json
import os

# List all tasks
def list_tasks(status_filter=None):
    if os.path.exists("tasks_data.json"):
        with open("tasks_data.json", "r") as f:
            content = f.read().strip()
            if content:
                tasks = json.loads(content)
                for task in tasks:
                    if status_filter is None or task["status"] == status_filter:
                        print(f"ID: {task['id']}, Description: {task['description']}, Status: {task['status']}, Created At: {task['createdAt']}, Updated At: {task['updatedAt']}")
            else:
                print("No tasks found.")
    else:
        print("tasks_data.json file does not exist.")


list_tasks('todo')