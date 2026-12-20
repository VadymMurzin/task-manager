tasks = [
    {
        "id": 1, "name": "Learn Python", "completed": True
    },
    {
        "id": 2, "name": "Learn SQL", "completed": False
    },
    {
        "id": 3, "name": "Read a book", "completed": False
    }]

max_id = 0
for task in tasks:
    if task["id"] > max_id:
        max_id = task["id"]

new_id = max_id + 1
print(f"New ID: {new_id}")

task_id = 2
for task in tasks:
    if task['id'] == task_id:
        task["completed"] = True
        break


print("======= YOUR TASKS =======")
for task in tasks:
    if task["completed"]:
        status = "Completed"
    else:
        status = "Pending"
    print(f"{task['id']} | {task['name']} | {status}")