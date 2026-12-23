from tasks import add_task, show_tasks, complete_task, delete_task
from storage import load_tasks, save_tasks


def show_menu():
    """Display the task manager menu."""
    print("""===== TASK MANAGER =====
    1. Add task
    2. Show tasks
    3. Complete task
    4. Delete task
    5. Exit""")


def main():
    """Run the main program loop."""
    try:
        tasks = load_tasks()
    except ValueError as err:
        print(f"Error: {err}")
        return

    while True:
        show_menu()
        choice = input("\nChoose an option:")
        if choice == "5":
            print("Goodbye!")
            break
        elif choice == "1":
            new_task_name = input("Enter new task name: ").strip()
            if not new_task_name:
                print("Task name cannot be empty.\n")
                continue
            add_task(tasks, new_task_name)
            save_tasks(tasks)
            print("Task added successfully.")
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            try:
                task_id = int(input("Enter task ID: "))
                result = complete_task(tasks, task_id)
                if result:
                    save_tasks(tasks)
                    print("Task completed successfully.")
                else:
                    print("Task not found.\n")
            except ValueError:
                print("Invalid task ID.\n")
                continue
        elif choice == "4":
            try:
                task_id = int(input("Enter task ID: "))
                result = delete_task(tasks, task_id)
                if result:
                    save_tasks(tasks)
                    print("Task deleted successfully.")
                else:
                    print("Task not found.\n")
            except ValueError:
                print("Invalid task ID.\n")
                continue
        else:
            print("Invalid option.\n")


if __name__ == "__main__":
    main()