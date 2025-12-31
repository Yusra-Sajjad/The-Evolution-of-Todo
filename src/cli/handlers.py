"""
Input validation helpers and user story handlers for Phase I CLI.

Reference: plan.md - Input validation strategy
Reference: spec.md - Error handling requirements
"""
from typing import Callable, TypeVar, Optional
from models.task import Task
from services.task_manager import TaskManager


T = TypeVar('T')


def get_numeric_input(prompt: str) -> int:
    """
    Get numeric input from user with re-prompt on invalid input.

    Args:
        prompt: Text to display when prompting for input

    Returns:
        int: Valid numeric input from user

    Reference: spec.md - Error handling, Invalid input types
    Reference: research.md - Decision 5: Input validation strategy
    """
    while True:
        try:
            value = input(prompt).strip()
            return int(value)
        except ValueError:
            print("Please enter a valid number\n")


def get_non_empty_input(prompt: str) -> str:
    """
    Get non-empty input from user with re-prompt on empty input.

    Args:
        prompt: Text to display when prompting for input

    Returns:
        str: Non-empty input from user (with leading/trailing whitespace stripped)

    Reference: spec.md - Error handling, Empty task description
    Reference: research.md - Decision 5: Input validation strategy
    """
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Task description cannot be empty\n")


# User Story Handlers


def add_task_handler(task_manager: TaskManager) -> None:
    """
    Handle Add Task operation.

    Reference: spec.md - User Story 1 (Add Task)
    Reference: spec.md - FR-002, FR-003, FR-010
    Reference: research.md - Decision 5, 6
    """
    description = get_non_empty_input("Enter task description: ")

    try:
        task = task_manager.add_task(description)
        print(f"✓ Task added successfully (ID: {task.id})\n")
    except ValueError as e:
        print(f"Error: {e}\n")


def view_tasks_handler(task_manager: TaskManager) -> None:
    """
    Handle View Task List operation.

    Reference: spec.md - User Story 2 (View Task List)
    Reference: spec.md - FR-004, FR-011
    Reference: research.md - Decision 9 (display format)
    """
    from cli.menu import display_tasks

    tasks = task_manager.list_tasks()
    display_tasks(tasks)


def update_task_handler(task_manager: TaskManager) -> None:
    """
    Handle Update Task operation.

    Reference: spec.md - User Story 3 (Update Task)
    Reference: spec.md - FR-005, FR-009, FR-010, FR-011
    """
    task_id = get_numeric_input("Enter task ID: ")

    try:
        new_description = get_non_empty_input("Enter new description: ")
        task_manager.update_task(task_id, new_description)
        print("✓ Task updated successfully\n")
    except ValueError as e:
        print(f"Error: {e}\n")


def delete_task_handler(task_manager: TaskManager) -> None:
    """
    Handle Delete Task operation.

    Reference: spec.md - User Story 4 (Delete Task)
    Reference: spec.md - FR-006, FR-009, FR-011
    """
    if task_manager.task_count() == 0:
        print("No tasks found. Cannot delete.\n")
        return

    task_id = get_numeric_input("Enter task ID: ")

    try:
        task_manager.delete_task(task_id)
        print("✓ Task deleted successfully\n")
    except ValueError as e:
        print(f"Error: {e}\n")


def mark_complete_handler(task_manager: TaskManager) -> None:
    """
    Handle Mark Task Complete operation.

    Reference: spec.md - User Story 5 (Mark Task Complete/Incomplete)
    Reference: spec.md - FR-007, FR-009, FR-011
    """
    if task_manager.task_count() == 0:
        print("No tasks found. Cannot mark complete.\n")
        return

    task_id = get_numeric_input("Enter task ID: ")

    try:
        task_manager.mark_complete(task_id)
        print("✓ Task marked as complete\n")
    except ValueError as e:
        print(f"Error: {e}\n")


def mark_incomplete_handler(task_manager: TaskManager) -> None:
    """
    Handle Mark Task Incomplete operation.

    Reference: spec.md - User Story 5 (Mark Task Complete/Incomplete)
    Reference: spec.md - FR-008, FR-009, FR-011
    """
    if task_manager.task_count() == 0:
        print("No tasks found. Cannot mark incomplete.\n")
        return

    task_id = get_numeric_input("Enter task ID: ")

    try:
        task_manager.mark_incomplete(task_id)
        print("✓ Task marked as incomplete\n")
    except ValueError as e:
        print(f"Error: {e}\n")
