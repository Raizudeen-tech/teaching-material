# Project 2: Todo List

## Description
Build a command-line to-do list application that saves tasks to a file so they persist between sessions.

## Features to Implement

### Core Features
- [x] Add a task with a title and priority (high/medium/low)
- [x] View all tasks with numbering and status indicators
- [x] Mark a task as complete
- [x] Delete a task
- [x] Save tasks to a JSON file automatically
- [x] Load tasks when the app starts

### Extended Features
- [x] Filter tasks by status (all/pending/completed)
- [x] Filter by priority
- [x] Edit a task's title
- [x] Show task statistics (total, completed, pending)

## Data Structure
Each task should be a dictionary:
```python
{
    "title": "Buy groceries",
    "priority": "high",
    "completed": False,
    "created": "2024-01-15 10:30:00"
}
```

## Sample Interaction
```
✅ TODO LIST
============
1. Add task
2. View tasks
3. Complete task
4. Delete task
5. Filter tasks
6. Statistics
7. Exit

Choice: 1
Task title: Buy groceries
Priority (high/medium/low): high
✅ Task added: "Buy groceries" [HIGH]

Choice: 2
📋 All Tasks:
  1. [ ] Buy groceries [HIGH] (Jan 15, 2024)
  2. [✓] Walk the dog [LOW] (Jan 14, 2024)
```

## Hints
- Use `json.dump()` and `json.load()` for file persistence
- Use `datetime.now().strftime()` for timestamps
- Store tasks as a list of dictionaries
- Use `os.path.exists()` to check if the data file exists before loading
