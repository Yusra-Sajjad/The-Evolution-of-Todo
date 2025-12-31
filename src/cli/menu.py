"""
Menu display functions for Phase I CLI.

Reference: plan.md - Menu display and task list formatting
"""


def display_menu() -> None:
    """
    Display the main menu with 7 numbered options.

    Reference: spec.md - CLI Interaction Flow, Main Menu Display
    """
    print("\n=========================================")
    print("         Todo List Manager")
    print("=========================================\n")

    print("1. Add Task")
    print("2. View Task List")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Mark Task Incomplete")
    print("7. Exit\n")


def display_tasks(tasks) -> None:
    """
    Display all tasks in formatted table with ID, description, status columns.

    Args:
        tasks: List of Task objects to display

    Reference: spec.md - CLI Interaction Flow, Input/Output Format
    Reference: plan.md - Task List Display Format
    """
    if not tasks:
        print("No tasks found.\n")
        return

    # Print header
    print("ID  Description                    Status")
    print("--- ----------------------------- ------------")

    # Print each task
    for task in tasks:
        # Truncate description if too long for display (keep to 37 chars)
        display_desc = task.description[:37]
        # Add "..." if truncated
        if len(task.description) > 37:
            display_desc += "..."

        # Display status: [x] for complete, [ ] for incomplete
        status = "[x]" if task.completed else "[ ]"

        print(f"{task.id:<4} {display_desc:<37} {status}")

    print()
