"""Unit tests for the Task model."""

import pytest
from datetime import datetime

from todo.models import TodoError, Task, TaskNotFoundError, EmptyDescriptionError, InvalidInputError


class TestTaskDataclass:
    """Tests for Task dataclass creation and behavior."""

    def test_task_creation_with_default_incomplete(self) -> None:
        """Test Task creation with default is_complete=False."""
        task = Task(id=1, description="Buy groceries")

        assert task.id == 1
        assert task.description == "Buy groceries"
        assert task.is_complete is False
        assert isinstance(task.created_at, datetime)

    def test_task_creation_with_all_fields(self) -> None:
        """Test Task with all fields specified."""
        created = datetime(2025, 1, 1, 12, 0, 0)
        task = Task(
            id=5,
            description="Complete project",
            is_complete=True,
            created_at=created
        )

        assert task.id == 5
        assert task.description == "Complete project"
        assert task.is_complete is True
        assert task.created_at == created

    def test_task_equality(self) -> None:
        """Test Task equality based on id, description, and is_complete."""
        created = datetime(2025, 1, 1, 12, 0, 0)
        task1 = Task(id=1, description="Task", is_complete=False, created_at=created)
        task2 = Task(id=1, description="Task", is_complete=False, created_at=created)
        task3 = Task(id=1, description="Task", is_complete=True, created_at=created)

        assert task1 == task2
        assert task1 != task3

    def test_task_inequality_with_non_task(self) -> None:
        """Test Task inequality with non-Task objects."""
        task = Task(id=1, description="Task")

        assert (task == "not a task") is False
        assert (task == 42) is False
        assert (task == None) is False


class TestExceptions:
    """Tests for custom exception classes."""

    def test_todo_error(self) -> None:
        """Test base TodoError exception."""
        error = TodoError("Test error message")
        assert error.message == "Test error message"
        assert str(error) == "Test error message"

    def test_task_not_found_error(self) -> None:
        """Test TaskNotFoundError includes task ID in message."""
        error = TaskNotFoundError(task_id=42)
        assert error.task_id == 42
        assert "42" in str(error)
        assert "not found" in str(error)

    def test_empty_description_error(self) -> None:
        """Test EmptyDescriptionError has correct message."""
        error = EmptyDescriptionError()
        assert "empty" in str(error).lower()

    def test_invalid_input_error_default_message(self) -> None:
        """Test InvalidInputError with default message."""
        error = InvalidInputError()
        assert "number" in str(error).lower()

    def test_invalid_input_error_custom_message(self) -> None:
        """Test InvalidInputError with custom message."""
        error = InvalidInputError("Custom error")
        assert "Custom error" in str(error)
