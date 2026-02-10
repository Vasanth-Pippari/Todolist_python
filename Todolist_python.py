import json  # For saving and loading tasks in JSON format

# File to store tasks
FILE_NAME = "tasks.json"

# Load tasks from file if exists
def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        tasks = []  # Start with empty list if file doesn't exist
    return tasks

# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

# Display all tasks
def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet!\n")
        return
    print("\nYour Tasks:")
    for idx, task in enumerate(tasks, start=1):
        status = "Done" if task["done"] else "Pending"
        print(f"{idx}. {task['task']} - {status}")
    print()

# Add a new task
def add_task(tasks):
    task_name = input("Enter a new task: ").strip()
    if task_name:
        tasks.append({"task": task_name, "done": False})
        print(f"Task '{task_name}' added!\n")
    else:
        print("Task cannot be empty!\n")

# Mark a task as done
def mark_done(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        choice = int(input("Enter task number to mark as done: "))
        if 1 <= choice <= len(tasks):
            tasks[choice-1]["done"] = True
            print(f"Task '{tasks[choice-1]['task']}' marked as done!\n")
        else:
            print("Invalid task number!\n")
    except ValueError:
        print("Please enter a valid number!\n")

# Delete a task
def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        choice = int(input("Enter task number to delete: "))
        if 1 <= choice <= len(tasks):
            removed_task = tasks.pop(choice-1)
            print(f"Task '{removed_task['task']}' deleted!\n")
        else:
            print("Invalid task number!\n")
    except ValueError:
        print("Please enter a valid number!\n")

# Main menu loop
def main():
    tasks = load_tasks()
    while True:
        print("===== TO-DO LIST MENU =====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again!\n")

# Run the program
if __name__ == "__main__":
    main()
