import json
import os 
from datetime import date

# Add task to the tracker
def add_task(task_id, task_description):
    task = {
        "id": task_id,
        "description": task_description,
        "status": "todo",
        "createdAt": str(date.today()),
        "updatedAt": str(date.today())
    }

    tasks = []

    if os.path.exists("tasks_data.json"):
        with open("tasks_data.json", "r") as f:
            content = f.read().strip()
            if content:
                tasks = json.loads(content)

    tasks.append(task)

    with open("tasks_data.json", "w") as f:
        json.dump(tasks, f, indent=4)


# add_task(1, "Complete the project documentation")
add_task(2, "do that thing")
# add_task(3, "do another thing")