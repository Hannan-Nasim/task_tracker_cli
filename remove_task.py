import json
import os

# Delete task from the tracker
def delete_task(task_id):
    if os.path.exists("tasks_data.json"):
        with open("tasks_data.json", "r") as f:
            content = f.read().strip()
            if content:
                tasks = json.loads(content)
                tasks = [task for task in tasks if task["id"] != task_id]
                with open("tasks_data.json", "w") as f:
                    json.dump(tasks, f, indent=4)

delete_task(2)