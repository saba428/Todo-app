"""Task data model and exceptions for the Todo application."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


class TodoError(Exception):
    """Base exception for todo application errors."""

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


class TaskNotFoundError(TodoError):
    """Raised when task ID does not exist."""

    def __init__(self, task_id: int) -> None:
        self.task_id = task_id
        message = f"Task with ID {task_id} not found."
        super().__init__(message)


class EmptyDescriptionError(TodoError):
    """Raised when description is empty or whitespace only."""

    def __init__(self) -> None:
        super().__init__("Description cannot be empty.")


class InvalidInputError(TodoError):
    """Raised when input cannot be parsed as expected."""

    def __init__(self, message: str = "Invalid input. Please enter a number.") -> None:
        super().__init__(message)


@dataclass
class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique identifier assigned at creation (1-based, sequential).
        description: The task text content (1-1000 characters).
        is_complete: Completion status toggle (default: False).
        created_at: Timestamp for ordering (auto-set on creation).
    """

    id: int
    description: str
    is_complete: bool = False
    created_at: datetime = field(default_factory=datetime.now)

    def __eq__(self, other: Any) -> bool:
        """Check equality based on id, description, and is_complete."""
        if not isinstance(other, Task):
            return NotImplemented
        return (
            self.id == other.id
            and self.description == other.description
            and self.is_complete == other.is_complete
        )

    def __hash__(self) -> int:
        """Make Task hashable based on id."""
        return hash(self.id)
