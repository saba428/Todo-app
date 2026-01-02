"""Service layer for Todo application business logic."""

from typing import List, Optional

from todo.models import Task, TodoError
from todo.storage import TaskStorage


class TodoService:
    """Service layer providing business logic for todo operations.

    This layer separates CLI concerns from storage logic, providing
    a clean API for the presentation layer.
    """

    def __init__(self, storage: Optional[TaskStorage] = None) -> None:
        """Initialize the service with optional storage.

        Args:
            storage: Optional TaskStorage instance. Creates new if None.
        """
        self._storage = storage if storage is not None else TaskStorage()

    @property
    def storage(self) -> TaskStorage:
        """Access the underlying storage for testing purposes."""
        return self._storage

    def add_task(self, description: str) -> Task:
        """Add a new task.

        Args:
            description: The task description (non-empty string).

        Returns:
            The newly created Task.

        Raises:
            TodoError: If description is empty.
        """
        return self._storage.add(description)

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID.

        Args:
            task_id: The unique task identifier.

        Returns:
            Task if found, None otherwise.
        """
        return self._storage.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks in creation order.

        Returns:
            List of all tasks sorted by creation time.
        """
        return self._storage.get_all()

    def update_task(self, task_id: int, description: str) -> bool:
        """Update a task's description.

        Args:
            task_id: The unique task identifier.
            description: The new description (non-empty string).

        Returns:
            True if update was successful.

        Raises:
            TodoError: If task not found or description is empty.
        """
        return self._storage.update(task_id, description)

    def delete_task(self, task_id: int) -> bool:
        """Delete a task.

        Args:
            task_id: The unique task identifier.

        Returns:
            True if deletion was successful.

        Raises:
            TodoError: If task not found.
        """
        return self._storage.delete(task_id)

    def mark_task_complete(self, task_id: int) -> bool:
        """Mark a task as complete.

        Args:
            task_id: The unique task identifier.

        Returns:
            True if operation was successful.

        Raises:
            TodoError: If task not found.
        """
        return self._storage.mark_complete(task_id)

    def mark_task_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete.

        Args:
            task_id: The unique task identifier.

        Returns:
            True if operation was successful.

        Raises:
            TodoError: If task not found.
        """
        return self._storage.mark_incomplete(task_id)

    @property
    def task_count(self) -> int:
        """Get the total number of tasks."""
        return self._storage.count
