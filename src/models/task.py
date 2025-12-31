"""
Task entity for Phase I - Basic Todo CLI

Reference: data-model.md - Task entity definition
"""
from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single todo item.

    Fields:
        id: int - Unique sequential integer identifier (starts from 1)
        description: str - User-provided text describing the task
        completed: bool - Completion status (True=Complete, False=Incomplete)
    """
    id: int
    description: str
    completed: bool

    def __post_init__(self):
        """Validate task fields after initialization."""
        # Validate ID is positive integer
        if self.id < 1:
            raise ValueError("Task ID must be positive integer")

        # Validate description is non-empty after stripping
        if not self.description.strip():
            raise ValueError("Task description cannot be empty")

        # Validate description length <= 500 characters
        if len(self.description) > 500:
            raise ValueError("Task description too long (max 500 characters)")

        # Strip leading/trailing whitespace from description
        self.description = self.description.strip()
