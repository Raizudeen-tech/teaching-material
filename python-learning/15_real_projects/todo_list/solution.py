"""
Project 2: Todo List — Complete Solution
==========================================

A command-line to-do list app with JSON file storage.
"""

import json
import os
from datetime import datetime


DATA_FILE = "todos.json"


def load_tasks():
    """Load tasks from JSON file."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            print("⚠️  Could not load tasks file. Starting fresh.")
            return []
    return []


def save_tasks(tasks):
    """Save tasks to JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(tasks):
    """Add a new task."""
    title = input("\nTask title: ").strip()
    if not title:
        print("❌ Task title cannot be empty!")
        return

    while True:
        priority = input("Priority (high/medium/low): ").strip().lower()
        if priority in ("high", "medium", "low"):
            break
        print("❌ Please enter 'high', 'medium', or 'low'.")

    task = {
        "title": title,
        "priority": priority,
        "completed": False,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Task added: \"{title}\" [{priority.upper()}]")


def view_tasks(tasks, filter_status="all"):
    """Display tasks with filters."""
    if filter_status == "pending":
        filtered = [t for t in tasks if not t["completed"]]
        label = "Pending"
    elif filter_status == "completed":
        filtered = [t for t in tasks if t["completed"]]
        label = "Completed"
    else:
        filtered = tasks
        label = "All"

    if not filtered:
        print(f"\n📋 No {label.lower()} tasks.")
        return filtered

    priority_tags = {"high": "[HIGH]", "medium": "[MED]", "low": "[LOW]"}

    print(f"\n📋 {label} Tasks ({len(filtered)}):")
    print("-" * 55)
    for i, task in enumerate(filtered, 1):
        status = "✓" if task["completed"] else " "
        tag = priority_tags.get(task["priority"], "")
        # Parse and format the date
        try:
            date_obj = datetime.strptime(task["created"], "%Y-%m-%d %H:%M:%S")
            date_str = date_obj.strftime("%b %d, %Y")
        except (ValueError, KeyError):
            date_str = "Unknown date"

        print(f"  {i}. [{status}] {task['title']} {tag} ({date_str})")
    print()

    return filtered


def complete_task(tasks):
    """Mark a task as completed."""
    pending = [t for t in tasks if not t["completed"]]
    if not pending:
        print("\n🎉 No pending tasks! Everything is done!")
        return

    print("\nPending tasks:")
    for i, task in enumerate(pending, 1):
        print(f"  {i}. {task['title']}")

    try:
        choice = int(input("\nTask number to complete: "))
        if 1 <= choice <= len(pending):
            task = pending[choice - 1]
            task["completed"] = True
            save_tasks(tasks)
            print(f"✅ Completed: \"{task['title']}\"")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")


def delete_task(tasks):
    """Delete a task."""
    if not tasks:
        print("\n📋 No tasks to delete.")
        return

    shown = view_tasks(tasks)
    if not shown:
        return

    try:
        choice = int(input("Task number to delete: "))
        if 1 <= choice <= len(shown):
            task = shown[choice - 1]
            confirm = input(f"Delete \"{task['title']}\"? (y/n): ").strip().lower()
            if confirm == "y":
                tasks.remove(task)
                save_tasks(tasks)
                print(f"🗑️  Deleted: \"{task['title']}\"")
            else:
                print("Cancelled.")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")


def edit_task(tasks):
    """Edit a task's title."""
    if not tasks:
        print("\n📋 No tasks to edit.")
        return

    view_tasks(tasks)

    try:
        choice = int(input("Task number to edit: "))
        if 1 <= choice <= len(tasks):
            task = tasks[choice - 1]
            print(f"Current title: {task['title']}")
            new_title = input("New title (press Enter to keep current): ").strip()
            if new_title:
                task["title"] = new_title
                save_tasks(tasks)
                print(f"✏️  Updated: \"{new_title}\"")
            else:
                print("No changes made.")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")


def filter_tasks(tasks):
    """Filter tasks by status or priority."""
    print("\nFilter by:")
    print("  1. Pending tasks")
    print("  2. Completed tasks")
    print("  3. High priority")
    print("  4. Medium priority")
    print("  5. Low priority")

    choice = input("Choice: ").strip()

    if choice == "1":
        view_tasks(tasks, "pending")
    elif choice == "2":
        view_tasks(tasks, "completed")
    elif choice in ("3", "4", "5"):
        priorities = {"3": "high", "4": "medium", "5": "low"}
        priority = priorities[choice]
        filtered = [t for t in tasks if t["priority"] == priority]
        if filtered:
            print(f"\n📋 {priority.upper()} priority tasks:")
            for i, task in enumerate(filtered, 1):
                status = "✓" if task["completed"] else " "
                print(f"  {i}. [{status}] {task['title']}")
            print()
        else:
            print(f"\nNo {priority} priority tasks found.")
    else:
        print("❌ Invalid choice.")


def show_statistics(tasks):
    """Show task statistics."""
    total = len(tasks)
    completed = sum(1 for t in tasks if t["completed"])
    pending = total - completed

    high = sum(1 for t in tasks if t["priority"] == "high")
    medium = sum(1 for t in tasks if t["priority"] == "medium")
    low = sum(1 for t in tasks if t["priority"] == "low")

    print(f"\n📊 Task Statistics")
    print("=" * 30)
    print(f"  Total tasks:     {total}")
    print(f"  Completed:       {completed}")
    print(f"  Pending:         {pending}")
    if total > 0:
        print(f"  Completion rate: {completed/total*100:.0f}%")
    print(f"\n  By Priority:")
    print(f"    High:   {high}")
    print(f"    Medium: {medium}")
    print(f"    Low:    {low}")
    print()


def todo_app():
    """Main application loop."""
    tasks = load_tasks()

    print("\n✅ TODO LIST")
    print("=" * 30)
    if tasks:
        pending = sum(1 for t in tasks if not t["completed"])
        print(f"  Loaded {len(tasks)} tasks ({pending} pending)")

    while True:
        print("\nMenu:")
        print("  1. Add task")
        print("  2. View all tasks")
        print("  3. Complete task")
        print("  4. Delete task")
        print("  5. Edit task")
        print("  6. Filter tasks")
        print("  7. Statistics")
        print("  8. Exit")

        choice = input("\nChoice: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            edit_task(tasks)
        elif choice == "6":
            filter_tasks(tasks)
        elif choice == "7":
            show_statistics(tasks)
        elif choice == "8":
            save_tasks(tasks)
            print("\n👋 Goodbye! Stay productive!")
            break
        else:
            print("❌ Invalid choice. Please enter 1-8.")


if __name__ == "__main__":
    todo_app()
