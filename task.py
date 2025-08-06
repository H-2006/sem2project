import os
import json
from models.task import Task

DATA_FILE = "data/todo_data.json"

def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            return [Task.from_dict(item) for item in data]
    return []

def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump([task.to_dict() for task in tasks], f, indent=4)

def add_task(tasks, description):
    tasks.append(Task(description))

def mark_done(tasks, index):
    if 0 <= index < len(tasks):
        tasks[index].done = True

def delete_task(tasks, index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
