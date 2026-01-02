"""Unit tests for TodoService."""

import pytest

from todo.models import Task, TaskNotFoundError, EmptyDescriptionError
from todo.service import TodoService
from todo.storage import TaskStorage


class TestTodoServiceAddTask:
    """Tests for TodoService.add_task() method."""

    def test_add_task_creates_and_returns_task(self) -> None:
        """Test add_task() creates and returns a new task."""
        service = TodoService()

        task = service.add_task("Buy groceries")

        assert task is not None
        assert task.id == 1
        assert task.description == "Buy groceries"
        assert task.is_complete is False

    def test_add_task_multiple_tasks(self) -> None:
        """Test adding multiple tasks."""
        service = TodoService()

        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")

        assert task1.id == 1
        assert task2.id == 2
        assert service.task_count == 2


class TestTodoServiceGetTask:
    """Tests for TodoService.get_task() method."""

    def test_get_task_returns_task(self) -> None:
        """Test get_task() returns the correct task."""
        service = TodoService()
        added = service.add_task("Get me")

        result = service.get_task(added.id)

        assert result is not None
        assert result.id == added.id
        assert result.description == "Get me"

    def test_get_task_returns_none_for_nonexistent(self) -> None:
        """Test get_task() returns None for non-existent ID."""
        service = TodoService()

        result = service.get_task(999)

        assert result is None


class TestTodoServiceGetAllTasks:
    """Tests for TodoService.get_all_tasks() method."""

    def test_get_all_tasks_returns_empty_list(self) -> None:
        """Test get_all_tasks() returns empty list for new service."""
        service = TodoService()

        result = service.get_all_tasks()

        assert result == []

    def test_get_all_tasks_returns_all_tasks(self) -> None:
        """Test get_all_tasks() returns all added tasks."""
        service = TodoService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        service.add_task("Task 3")

        result = service.get_all_tasks()

        assert len(result) == 3


class TestTodoServiceUpdateTask:
    """Tests for TodoService.update_task() method."""

    def test_update_task_success(self) -> None:
        """Test update_task() updates the description."""
        service = TodoService()
        task = service.add_task("Original")

        result = service.update_task(task.id, "Updated")

        assert result is True
        assert task.description == "Updated"

    def test_update_task_raises_for_nonexistent(self) -> None:
        """Test update_task() raises TaskNotFoundError for non-existent ID."""
        service = TodoService()

        with pytest.raises(TaskNotFoundError):
            service.update_task(999, "New description")

    def test_update_task_raises_for_empty_description(self) -> None:
        """Test update_task() raises EmptyDescriptionError for empty description."""
        service = TodoService()
        task = service.add_task("Valid")

        with pytest.raises(EmptyDescriptionError):
            service.update_task(task.id, "")


class TestTodoServiceDeleteTask:
    """Tests for TodoService.delete_task() method."""

    def test_delete_task_success(self) -> None:
        """Test delete_task() removes the task."""
        service = TodoService()
        task = service.add_task("To delete")
        assert service.task_count == 1

        result = service.delete_task(task.id)

        assert result is True
        assert service.get_task(task.id) is None
        assert service.task_count == 0

    def test_delete_task_raises_for_nonexistent(self) -> None:
        """Test delete_task() raises TaskNotFoundError for non-existent ID."""
        service = TodoService()

        with pytest.raises(TaskNotFoundError):
            service.delete_task(999)


class TestTodoServiceMarkComplete:
    """Tests for TodoService.mark_task_complete() method."""

    def test_mark_complete_success(self) -> None:
        """Test mark_task_complete() sets is_complete to True."""
        service = TodoService()
        task = service.add_task("Complete me")

        result = service.mark_task_complete(task.id)

        assert result is True
        assert task.is_complete is True

    def test_mark_complete_raises_for_nonexistent(self) -> None:
        """Test mark_task_complete() raises TaskNotFoundError for non-existent ID."""
        service = TodoService()

        with pytest.raises(TaskNotFoundError):
            service.mark_task_complete(999)


class TestTodoServiceMarkIncomplete:
    """Tests for TodoService.mark_task_incomplete() method."""

    def test_mark_incomplete_success(self) -> None:
        """Test mark_task_incomplete() sets is_complete to False."""
        service = TodoService()
        task = service.add_task("Incomplete me")
        task.is_complete = True

        result = service.mark_task_incomplete(task.id)

        assert result is True
        assert task.is_complete is False

    def test_mark_incomplete_raises_for_nonexistent(self) -> None:
        """Test mark_task_incomplete() raises TaskNotFoundError for non-existent ID."""
        service = TodoService()

        with pytest.raises(TaskNotFoundError):
            service.mark_task_incomplete(999)


class TestTodoServiceErrorPropagation:
    """Tests for error propagation from storage layer."""

    def test_errors_from_storage_are_propagated(self) -> None:
        """Test that storage errors are properly propagated."""
        service = TodoService()
        service.add_task("Task 1")

        # get_task returns None for non-existent ID (doesn't raise)
        assert service.get_task(999) is None

        # TaskNotFoundError should propagate for operations that modify
        with pytest.raises(TaskNotFoundError):
            service.update_task(999, "New")

        with pytest.raises(TaskNotFoundError):
            service.delete_task(999)

        with pytest.raises(TaskNotFoundError):
            service.mark_task_complete(999)

        with pytest.raises(TaskNotFoundError):
            service.mark_task_incomplete(999)

    def test_empty_description_error_propagates(self) -> None:
        """Test that EmptyDescriptionError propagates correctly."""
        service = TodoService()

        with pytest.raises(EmptyDescriptionError):
            service.add_task("")

        task = service.add_task("Valid")
        with pytest.raises(EmptyDescriptionError):
            service.update_task(task.id, "  ")
