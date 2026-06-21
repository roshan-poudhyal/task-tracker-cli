from task_store import load_tasks, save_tasks
from datetime import datetime

def get_task_by_id(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None

def get_next_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1

def add_task(description):
    tasks = load_tasks()

    task = {
        "id": get_next_id(tasks),
        "description": description,
        "status": "todo",
        "createdAt": str(datetime.now()),
        "updatedAt": str(datetime.now())
    }

    tasks.append(task)
    save_tasks(tasks)

    print(f"Task added successfully (ID: {task['id']})")

def update_task(task_id, new_description):
    tasks = load_tasks()

    task = get_task_by_id(tasks, task_id)

    if not task:
        print("Task not found")
        return

    task["description"] = new_description
    task["updatedAt"] = str(datetime.now())

    save_tasks(tasks)

    print("Task updated successfully")

def delete_task(task_id):
    tasks = load_tasks()

    tasks = [task for task in tasks if task["id"] != task_id]

    save_tasks(tasks)

    print("Task deleted successfully")

def mark_in_progress(task_id):
    tasks = load_tasks()

    task = get_task_by_id(tasks, task_id)
    if not task:
        print("Task not found")
        return

    task["status"] = "in-progress"
    task["updatedAt"] = str(datetime.now())

    save_tasks(tasks)

    print("Task marked as in-progress")

def mark_done(task_id):
    tasks = load_tasks()

    task = get_task_by_id(tasks, task_id)
    if not task:
        print("Task not found")
        return

    task["status"] = "done"
    task["updatedAt"] = str(datetime.now())

    save_tasks(tasks)

    print("Task marked as done")

def list_tasks(status=None):
    tasks = load_tasks()

    if status:
        tasks = [task for task in tasks if task["status"] == status]

    if not tasks:
        print("No tasks found")
        return

    for task in tasks:
        print(f"""
ID: {task['id']}
Description: {task['description']}
Status: {task['status']}
Created: {task['createdAt']}
Updated: {task['updatedAt']}
""")