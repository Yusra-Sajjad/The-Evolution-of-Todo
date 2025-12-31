"""
TaskManager for in-memory task storage and operations.

Reference: plan.md - TaskManager class with CRUD operations
"""
from typing import List
from models.task import Task


class TaskManager:
    """
    Manages in-memory task storage and provides CRUD operations.

    Attributes:
        tasks: List[Task] - All tasks stored in memory
        next_id: int - Next sequential ID to assign (starts at 1)
    """

    def __init__(self):
        """Initialize empty task list and ID counter."""
        self.tasks: List[Task] = []
        self.next_id: int = 1

    def add_task(self, description: str) -> Task:
        """
        Add a new task with sequential ID and default incomplete status.

        Args:
            description: Non-empty task description

        Returns:
            Task: Created task object

        Raises:
            ValueError: If description is empty after stripping
        """
        # Validate description non-empty (will raise ValueError if empty)
        task = Task(id=self.next_id, description=description, completed=False)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_task(self, task_id: int) -> Task:
        """
        Find task by ID.

        Args:
            task_id: Sequential integer ID

        Returns:
            Task: Task object with matching ID

        Raises:
            ValueError: If task ID not found in task list
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} not found")

    def list_tasks(self) -> List[Task]:
        """
        Return all tasks in creation order.

        Returns:
            List[Task]: Copy of task list
        """
        return list(self.tasks)  # Return copy to prevent external modification

    def update_task(self, task_id: int, new_description: str) -> None:
        """
        Update task description.

        Args:
            task_id: Sequential integer ID of task to update
            new_description: New non-empty description

        Raises:
            ValueError: If task ID not found or description is empty
        """
        task = self.get_task(task_id)
        # Validate non-empty (will raise ValueError if empty)
        task.description = new_description.strip()

    def delete_task(self, task_id: int) -> None:
        """
        Delete task from list.

        Args:
            task_id: Sequential integer ID of task to delete

        Raises:
            ValueError: If task ID not found
        """
        task = self.get_task(task_id)
        self.tasks.remove(task)
        # Note: IDs are not reused (per spec)

    def mark_complete(self, task_id: int) -> None:
        """
        Mark task as complete.

        Args:
            task_id: Sequential integer ID of task to mark

        Raises:
            ValueError: If task ID not found
        """
        task = self.get_task(task_id)
        task.completed = True

    def mark_incomplete(self, task_id: int) -> None:
        """
        Mark task as incomplete.

        Args:
            task_id: Sequential integer ID of task to mark

        Raises:
            ValueError: If task ID not found
        """
        task = self.get_task(task_id)
        task.completed = False

    def task_count(self) -> int:
        """
        Return number of tasks in list.

        Returns:
            int: Number of tasks
        """
        return len(self.tasks)
