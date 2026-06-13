"""
Project 2: Todo List — Starter Code
=====================================

Build a command-line to-do list app with file storage.
Fill in each function where you see TODO.
"""

import json
import os
from datetime import datetime


DATA_FILE = "todos.json"


def load_tasks():
    """
    Load tasks from the JSON file.
    Return an empty list if the file doesn't exist.
    
    Returns: list of task dictionaries
    """
    # TODO: Check if file exists, load and return tasks
    # If file doesn't exist, return empty list
    pass


def save_tasks(tasks):
    """
    Save tasks to the JSON file.
    
    Parameters:
        tasks (list): List of task dictionaries
    """
    # TODO: Write tasks to JSON file with nice formatting
    pass


def add_task(tasks):
    """
    Add a new task to the list.
    Ask user for title and priority.
    
    Each task is a dict: {title, priority, completed, created}
    """
    # TODO: Get title from user
    # TODO: Get priority (high/medium/low) with validation
    # TODO: Create task dict with completed=False and current timestamp
    # TODO: Append to tasks list
    # TODO: Save tasks
    pass


def view_tasks(tasks, filter_status="all"):
    """
    Display tasks with numbering and status.
    
    Parameters:
        tasks (list): List of task dicts
        filter_status (str): "all", "pending", or "completed"
    """
    # TODO: Filter tasks based on filter_status
    # TODO: Display each task with:
    #   - Number
    #   - Status indicator: [✓] for completed, [ ] for pending
    #   - Title
    #   - Priority tag [HIGH], [MED], [LOW]
    #   - Creation date
    # TODO: Handle empty list case
    pass


def complete_task(tasks):
    """
    Mark a task as completed.
    Show pending tasks and ask which one to complete.
    """
    # TODO: Show pending tasks
    # TODO: Ask for task number
    # TODO: Mark as completed
    # TODO: Save tasks
    pass


def delete_task(tasks):
    """
    Delete a task from the list.
    Show all tasks and ask which one to delete.
    """
    # TODO: Show all tasks
    # TODO: Ask for task number
    # TODO: Confirm deletion
    # TODO: Remove from list
    # TODO: Save tasks
    pass


def show_statistics(tasks):
    """
    Show task statistics: total, completed, pending, by priority.
    """
    # TODO: Calculate and display statistics
    pass


def todo_app():
    """Main todo list application loop."""
    tasks = load_tasks()
    
    print("\n✅ TODO LIST")
    print("=" * 30)
    
    while True:
        # TODO: Display menu
        # TODO: Get user choice
        # TODO: Handle each option
        # TODO: Save tasks after modifications
        pass


if __name__ == "__main__":
    todo_app()
