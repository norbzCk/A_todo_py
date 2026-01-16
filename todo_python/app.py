import json
from datetime import datetime

FILENAME = "tasks.json"

# Load tasks from file
try:
    with open(FILENAME, "r") as f:
        tasks = json.load(f)
except FileNotFoundError:
    tasks = []

def save_tasks():
    with open(FILENAME, "w") as f:
        json.dump(tasks, f, indent=4)

def show_menu():
    print("\n===== A TO-DO LIST  =====")
    print("1. View tasks")
    print("2. Add task")
    print("3. Delete task")
    print("4. Mark task as done/undone")
    print("5. Search tasks")
    print("6. Exit")

def view_tasks():
    if not tasks:
        print("No tasks yet!")
    else:
        print("\nYour tasks:")
        for i, task in enumerate(tasks, start=1):
            status = "✅" if task["done"] else "❌"
            print(f"{i}. [{status}] {task['title']} (Priority: {task['priority']}, Due: {task['due']})")

def add_task():
    title = input("Enter task title: ")
    priority = input("Enter priority (Low/Medium/High): ").capitalize()
    due = input("Enter due date (YYYY-MM-DD) or leave blank: ")
    
    # Validate date
    if due:
        try:
            datetime.strptime(due, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format! Setting due date as 'N/A'.")
            due = "N/A"
    else:
        due = "N/A"

    task = {"title": title, "priority": priority, "due": due, "done": False}
    tasks.append(task)
    save_tasks()
    print(f"Task '{title}' added!")

def delete_task():
    view_tasks()
    if tasks:
        try:
            index = int(input("Enter task number to delete: "))
            if 1 <= index <= len(tasks):
                removed = tasks.pop(index - 1)
                save_tasks()
                print(f"Task '{removed['title']}' deleted!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Enter a valid number!")

def mark_task():
    view_tasks()
    if tasks:
        try:
            index = int(input("Enter task number to toggle done/undone: "))
            if 1 <= index <= len(tasks):
                tasks[index - 1]["done"] = not tasks[index - 1]["done"]
                save_tasks()
                status = "done" if tasks[index - 1]["done"] else "undone"
                print(f"Task '{tasks[index - 1]['title']}' marked as {status}.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Enter a valid number!")

def search_tasks():
    keyword = input("Enter keyword to search: ").lower()
    found = [task for task in tasks if keyword in task["title"].lower()]
    if found:
        print("\nSearch results:")
        for i, task in enumerate(found, start=1):
            status = "✅" if task["done"] else "❌"
            print(f"{i}. [{status}] {task['title']} (Priority: {task['priority']}, Due: {task['due']})")
    else:
        print("No tasks found with that keyword.")


while True:
    show_menu()
    choice = input("Choose an option: ")
    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        mark_task()
    elif choice == "5":
        search_tasks()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
