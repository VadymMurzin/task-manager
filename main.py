from tasks import add_task, show_tasks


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
    tasks = []
    while True:
        show_menu()
        choice = input("\nChoose an option:")
        if choice == "5":
            print("Goodbye!")
            break
        elif choice == "1":
            new_task_name  = input("Enter new task name: ").strip()
            if not new_task_name:
                print("Task name cannot be empty.\n")
                continue
            add_task(tasks, new_task_name)
            print("Task added successfully.")
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            print("You chose to complete tasks")
        elif choice == "4":
            print("You chose to delete tasks")
        else:
            print("Invalid option.\n")


if __name__ == "__main__":
    main()