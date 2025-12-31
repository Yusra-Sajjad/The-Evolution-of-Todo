# Quickstart Guide: Phase I - Basic Todo CLI

**Feature**: Phase I - Basic Todo CLI
**Date**: 2025-12-29
**Purpose**: Get the Todo CLI application running in under 5 minutes

## Prerequisites

- Python 3.11 or higher installed
- Basic familiarity with command-line interface
- Terminal or console application

## Installation

### 1. Clone or Navigate to Project

```bash
cd /path/to/todo-app
```

### 2. (Optional) Create Virtual Environment

```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Verify Python Version

```bash
python --version
# Expected: Python 3.11.0 or higher
```

No additional dependencies required (Python standard library only).

## Running the Application

### Start the Application

```bash
python src/main.py
```

The application will display the main menu:

```
========================================
         Todo List Manager
========================================

1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

Select an option (1-7):
```

## Example Usage

### Adding Tasks

```
Select an option (1-7): 1

Enter task description: Buy groceries

✓ Task added successfully (ID: 1)
```

Add multiple tasks:

```
Select an option (1-7): 1

Enter task description: Complete project proposal

✓ Task added successfully (ID: 2)
```

### Viewing Tasks

```
Select an option (1-7): 2

ID  Description                    Status
--- ----------------------------- ------------
 1  Buy groceries                   [ ]
 2  Complete project proposal        [ ]
```

### Updating a Task

```
Select an option (1-7): 3

Enter task ID: 1

Enter new description: Buy groceries for dinner

✓ Task updated successfully
```

### Marking Tasks Complete

```
Select an option (1-7): 5

Enter task ID: 1

✓ Task marked as complete
```

View updated list:

```
Select an option (1-7): 2

ID  Description                    Status
--- ----------------------------- ------------
 1  Buy groceries for dinner         [x]
 2  Complete project proposal        [ ]
```

### Deleting a Task

```
Select an option (1-7): 4

Enter task ID: 2

✓ Task deleted successfully
```

### Exiting the Application

```
Select an option (1-7): 7

Goodbye!
```

## Common Scenarios

### Complete Workflow

Add → View → Mark Complete → View → Delete:

```
1. Add Task: "Review pull request" (ID: 1)
2. View List: See task with [ ] status
3. Mark Complete: ID 1
4. View List: See task with [x] status
5. Delete Task: ID 1
```

### Handling Errors

**Invalid Menu Option**:
```
Select an option (1-7): 9

Invalid option. Please select 1-7
```

**Invalid Task ID**:
```
Enter task ID: 99

Task with ID 99 not found
```

**Empty Description**:
```
Enter task description:

Task description cannot be empty
```

**Non-Numeric Input**:
```
Enter task ID: abc

Please enter a valid number
```

## Application Limits

- Maximum tasks per session: 1000
- Maximum description length: 500 characters
- All tasks lost on exit (no persistence)
- Single session only (restart clears all tasks)

## Features Reference

| Menu Option | Description |
|-------------|-------------|
| 1. Add Task | Add a new task with description |
| 2. View Task List | Display all tasks with ID, description, status |
| 3. Update Task | Change description of existing task |
| 4. Delete Task | Remove task from list |
| 5. Mark Task Complete | Mark task as done [x] |
| 6. Mark Task Incomplete | Mark task as not done [ ] |
| 7. Exit | Close application (all tasks lost) |

## Task Status Legend

- `[ ]` - Incomplete (not done)
- `[x]` - Complete (done)

## Troubleshooting

### Python Not Found

**Error**: `python: command not found`

**Solution**:
- Install Python from https://python.org
- Or use `python3` instead of `python` on some systems

### Module Not Found

**Error**: `ModuleNotFoundError: No module named 'src'`

**Solution**:
- Ensure you're in the project root directory (contains src/ folder)
- Or use: `python -m src.main`

### Permission Denied (Unix/Linux/macOS)

**Error**: `Permission denied`

**Solution**:
```bash
chmod +x src/main.py
./src/main.py
```

## Tips

- Task IDs are sequential (1, 2, 3, ...) and never reused
- Deleted tasks' IDs are gone forever
- Task descriptions support multiple lines and special characters
- Use clear, specific descriptions for easy identification
- Periodically view your task list to stay organized

## Next Steps

After running the application:

1. Try all 7 menu options
2. Add 5-10 tasks to populate your list
3. Practice marking tasks complete and incomplete
4. Experiment with updating and deleting
5. Review error messages for invalid inputs

## Feedback

For issues or suggestions, please refer to:
- Feature specification: `spec.md`
- Implementation plan: `plan.md`
- Data model: `data-model.md`
