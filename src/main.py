"""
Main application entry point for Phase I - Basic Todo CLI.

Reference: plan.md - Application Boot and Exit flow
Reference: spec.md - FR-013 (return to menu), FR-014 (exit option)
"""
from services.task_manager import TaskManager
from cli.menu import display_menu
from cli.handlers import (
    add_task_handler,
    view_tasks_handler,
    update_task_handler,
    delete_task_handler,
    mark_complete_handler,
    mark_incomplete_handler,
)


def main() -> None:
    """
    Main application: Initialize TaskManager and enter main menu loop.

    Reference: spec.md - CLI Interaction Flow, User Interaction Sequence
    Reference: plan.md - Main Menu Loop
    """
    # Initialize TaskManager with empty task list
    task_manager = TaskManager()

    # Main menu loop
    while True:
        # Display menu
        display_menu()

        # Get user input
        choice = input("Select an option (1-7): ").strip()

        # Process user choice
        if choice == "1":
            # Add Task
            add_task_handler(task_manager)
        elif choice == "2":
            # View Task List
            view_tasks_handler(task_manager)
        elif choice == "3":
            # Update Task
            update_task_handler(task_manager)
        elif choice == "4":
            # Delete Task
            delete_task_handler(task_manager)
        elif choice == "5":
            # Mark Task Complete
            mark_complete_handler(task_manager)
        elif choice == "6":
            # Mark Task Incomplete
            mark_incomplete_handler(task_manager)
        elif choice == "7":
            # Exit - terminate application
            print("Goodbye!\n")
            break
        else:
            # Invalid menu selection
            print("Invalid option. Please select 1-7\n")


if __name__ == "__main__":
    """
    Execution guard for direct Python script execution.

    Enables: python src/main.py
    Reference: plan.md - Application entry point
    """
    main()
