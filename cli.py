from services.task_service import load_tasks, save_tasks, add_task, mark_done, delete_task

def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks in your To-Do list.\n")
        return
    print("\nYour To-Do List:")
    for i, task in enumerate(tasks, 1):
        status = "✓" if task.done else "✗"
        print(f"{i}. [{status}] {task.description}")
    print()

def menu():
    tasks = load_tasks()
    while True:
        print("\n--- To-Do List Menu ---")
        print("1. Show tasks")
        print("2. Add task")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            description = input("Enter a new task: ").strip()
            if description:
                add_task(tasks, description)
                save_tasks(tasks)
                print("Task added.")
            else:
                print("Empty task not added.")
        elif choice == "3":
            show_tasks(tasks)
            if tasks:
                try:
                    idx = int(input("Enter task number to mark done: ")) - 1
                    mark_done(tasks, idx)
                    save_tasks(tasks)
                    print("Task marked as done.")
                except (ValueError, IndexError):
                    print("Invalid task number.")
        elif choice == "4":
            show_tasks(tasks)
            if tasks:
                try:
                    idx = int(input("Enter task number to delete: ")) - 1
                    delete_task(tasks, idx)
                    save_tasks(tasks)
                    print("Task deleted.")
                except (ValueError, IndexError):
                    print("Invalid task number.")
        elif choice == "5":
            save_tasks(tasks)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-5.")
