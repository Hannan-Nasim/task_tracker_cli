import json
import os
from datetime import date

# Update task
def update(task_id, task_description):
    if not os.path.exists("tasks_data.json"):
        print("tasks_data.json file does not exist. Creating a new one.")
        return
    
    with open("tasks_data.json", "r") as f:
        tasks = json.load(f)
    
    task_found = False

    for task in tasks:
        if task["id"] == task_id:
            task_found = True
            if task_description:
                task["description"] = task_description
            task["updatedAt"] = str(date.today())
            break

    if not task_found:
        print(f"Task with ID {task_id} not found.")
        return
    
    with open("tasks_data.json", "w") as f:
        json.dump(tasks, f, indent=4)
    
    print(f"Task with ID {task_id} has been updated.")

# Example usage
update(5, "Task one")