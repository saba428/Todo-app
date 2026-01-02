"""In-memory storage for Task entities."""

from typing import Dict, List, Optional

from todo.models import Task, TaskNotFoundError, EmptyDescriptionError


class TaskStorage:
    """In-memory storage for tasks with O(1) access by ID.

    Attributes:
        _tasks: Dictionary mapping task ID to Task instance.
        _next_id: Counter for the next sequential ID to assign.
    """

    def __init__(self) -> None:
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    @property
    def count(self) -> int:
        """Return the total number of tasks in storage."""
        return len(self._tasks)

    def add(self, description: str) -> Task:
        """Create a new task with a sequential ID.

        Args:
            description: The task description (non-empty string).

        Returns:
            The newly created Task instance.

        Raises:
            EmptyDescriptionError: If description is empty or whitespace only.
        """
        self._validate_description(description)

        task = Task(
            id=self._next_id,
            description=description,
            is_complete=False
        )
        self._tasks[task.id] = task
        self._next_id += 1

        return task

    def get(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by its ID.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            The Task instance if found, None otherwise.
        """
        return self._tasks.get(task_id)

    def get_all(self) -> List[Task]:
        """Return all tasks ordered by creation time (FIFO).

        Returns:
            List of all tasks sorted by created_at timestamp.
        """
        return sorted(self._tasks.values(), key=lambda t: t.created_at)

    def update(self, task_id: int, description: str) -> bool:
        """Update a task's description.

        Args:
            task_id: The unique identifier of the task.
            description: The new task description (non-empty string).

        Returns:
            True if the update was successful.

        Raises:
            TaskNotFoundError: If task_id does not exist.
            EmptyDescriptionError: If description is empty or whitespace only.
        """
        task = self._get_or_raise(task_id)
        self._validate_description(description)

        task.description = description
        return True

    def delete(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            True if the deletion was successful.

        Raises:
            TaskNotFoundError: If task_id does not exist.
        """
        self._get_or_raise(task_id)
        del self._tasks[task_id]
        return True

    def mark_complete(self, task_id: int) -> bool:
        """Mark a task as complete.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            True if the operation was successful.

        Raises:
            TaskNotFoundError: If task_id does not exist.
        """
        task = self._get_or_raise(task_id)
        task.is_complete = True
        return True

    def mark_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            True if the operation was successful.

        Raises:
            TaskNotFoundError: If task_id does not exist.
        """
        task = self._get_or_raise(task_id)
        task.is_complete = False
        return True

    def _get_or_raise(self, task_id: int) -> Task:
        """Retrieve a task or raise TaskNotFoundError.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            The Task instance.

        Raises:
            TaskNotFoundError: If task_id does not exist.
        """
        task = self._tasks.get(task_id)
        if task is None:
            raise TaskNotFoundError(task_id)
        return task

    def _validate_description(self, description: str) -> None:
        """Validate that description is not empty or whitespace only.

        Args:
            description: The description to validate.

        Raises:
            EmptyDescriptionError: If description is empty or whitespace only.
        """
        if not description or not description.strip():
            raise EmptyDescriptionError()
