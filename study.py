import json
from datetime import datetime
from pathlib import Path

FILE_PATH =Path("tasks.json")


def load_tasks():
    if not FILE_PATH.exists():
        return[]
    with open(FILE_PATH, mode="r", encoding="utf-8") as file:
        return json.load(file)
    
def save_tasks(tasks):
    with open(FILE_PATH, mode="w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)
        
def add_task(tasks):
    subject = input("Subject or Course: ").strip()
    topic = input("Task or Topic: ").strip()

    while True:
        due_str = input("Due Date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(due_str, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid format. Use YYYY-MM-DD (e.g., 2026-12-25).")

    tasks.append({
        "subject": subject,
        "topic": topic,
        "due_date": due_str,
        "completed": False

    })
    save_tasks(tasks)
    print(f"Added: {subject} - {topic} - (Due: {due_str})\n")

def view_tasks(tasks):
    if not tasks:
        print("No study tasks saved yet.\n")
        return

    today = datetime.now().date()
    print("\n--- Study & Task Schedule ---")
    for index, task in enumerate(tasks, start=1):
        status = "Done" if task["completed"] else "pending"
        due_date = datetime.strptime(task["due_date"], "%Y-%m-%d").date()
        days_left = (due_date - today).days

        if task["completed"]:
            timing = "completed"
        elif days_left < 0:
            timing = f"Overdue by {abs(days_left)} day(s)"
        elif days_left == 0:
            timing = "Due Today"
        else:
            timing = f"{days_left} day(s) left"

        print(f"{index}. [{status}] {task['subject']}: {task['topic']} | {task['due_date']} ({timing})")
    print()

def  complete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return

    try:
        choice = int(input("Enter task number to mark complete: "))
        if 1 <= choice <=len(tasks):
            tasks[choice - 1]["completed"] = True
            save_tasks(tasks)
            print("Task marked as completed!\n")
        else:
            print("Invalid task number.\n")
    except ValueError:
        print("please enter a valid number.\n")

def main():
    tasks = load_tasks()
    while True:
        print("1. Add Study Task")
        print("2. View Schedule")
        print("3. Mark Task Complete")
        print("4. Exit")
        choice = input("choose an option (1-4):").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, 3, or 4.\n")


if __name__ == "__main__":
    main()



