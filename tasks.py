def generate_id(tasks):
    """Generate a new task ID."""
    max_id = 0
    for task in tasks:
        if task["id"] > max_id:
            max_id = task["id"]

    new_id = max_id + 1
    return new_id


def add_task(tasks, name):
    """Add a new task to the list."""
    new_id = generate_id(tasks)
    new_task = {"id": new_id, "name": name, "completed": False}
    tasks.append(new_task)


def show_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("No tasks found.")
        return
    print("======= YOUR TASKS =======")
    for task in tasks:
        if task["completed"]:
            status = "Completed"
        else:
            status = "Pending"
        print(f"{task['id']} | {task['name']} | {status}")


def complete_task(tasks, task_id):
    """Mark a task as completed."""
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return True

    return False


def delete_task(tasks, task_id):
    """Delete a task by its ID."""
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(index)
            return True

    return False