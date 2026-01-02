"""Unit tests for TaskStorage."""

import pytest

from todo.models import Task, TaskNotFoundError, EmptyDescriptionError
from todo.storage import TaskStorage


class TestTaskStorageAdd:
    """Tests for TaskStorage.add() method."""

    def test_add_creates_task_with_sequential_id(self) -> None:
        """Test add() creates task with sequential ID starting at 1."""
        storage = TaskStorage()

        task1 = storage.add("Task 1")
        task2 = storage.add("Task 2")
        task3 = storage.add("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_sets_correct_fields(self) -> None:
        """Test add() sets correct description and is_complete."""
        storage = TaskStorage()
        task = storage.add("Buy groceries")

        assert task.description == "Buy groceries"
        assert task.is_complete is False
        assert task.created_at is not None

    def test_add_empty_description_raises_error(self) -> None:
        """Test add() raises EmptyDescriptionError for empty description."""
        storage = TaskStorage()

        with pytest.raises(EmptyDescriptionError):
            storage.add("")

    def test_add_whitespace_only_description_raises_error(self) -> None:
        """Test add() raises error for whitespace-only description."""
        storage = TaskStorage()

        with pytest.raises(EmptyDescriptionError):
            storage.add("   ")

    def test_add_increases_count(self) -> None:
        """Test add() increases task count."""
        storage = TaskStorage()

        assert storage.count == 0
        storage.add("Task 1")
        assert storage.count == 1
        storage.add("Task 2")
        assert storage.count == 2


class TestTaskStorageGet:
    """Tests for TaskStorage.get() method."""

    def test_get_returns_none_for_nonexistent_id(self) -> None:
        """Test get() returns None for non-existent task ID."""
        storage = TaskStorage()

        result = storage.get(999)
        assert result is None

    def test_get_returns_correct_task(self) -> None:
        """Test get() returns the correct task by ID."""
        storage = TaskStorage()
        added = storage.add("Find task")

        retrieved = storage.get(added.id)

        assert retrieved is not None
        assert retrieved.id == added.id
        assert retrieved.description == "Find task"


class TestTaskStorageUpdate:
    """Tests for TaskStorage.update() method."""

    def test_update_modifies_description(self) -> None:
        """Test update() modifies the task description."""
        storage = TaskStorage()
        task = storage.add("Original description")

        result = storage.update(task.id, "New description")

        assert result is True
        assert task.description == "New description"

    def test_update_nonexistent_task_raises_error(self) -> None:
        """Test update() raises TaskNotFoundError for non-existent ID."""
        storage = TaskStorage()

        with pytest.raises(TaskNotFoundError):
            storage.update(999, "New description")

    def test_update_with_empty_description_raises_error(self) -> None:
        """Test update() raises EmptyDescriptionError for empty description."""
        storage = TaskStorage()
        task = storage.add("Valid description")

        with pytest.raises(EmptyDescriptionError):
            storage.update(task.id, "")


class TestTaskStorageDelete:
    """Tests for TaskStorage.delete() method."""

    def test_delete_removes_task(self) -> None:
        """Test delete() removes the task from storage."""
        storage = TaskStorage()
        task = storage.add("To delete")
        assert storage.count == 1

        result = storage.delete(task.id)

        assert result is True
        assert storage.count == 0
        assert storage.get(task.id) is None

    def test_delete_nonexistent_task_raises_error(self) -> None:
        """Test delete() raises TaskNotFoundError for non-existent ID."""
        storage = TaskStorage()

        with pytest.raises(TaskNotFoundError):
            storage.delete(999)

    def test_delete_preserves_remaining_task_ids(self) -> None:
        """Test that deleting a task doesn't renumber remaining tasks."""
        storage = TaskStorage()
        task1 = storage.add("Task 1")
        task2 = storage.add("Task 2")
        task3 = storage.add("Task 3")

        storage.delete(task2.id)

        # task1 and task3 should retain their original IDs
        assert storage.get(1).id == 1
        assert storage.get(3).id == 3
        assert storage.get(2) is None


class TestTaskStorageMarkComplete:
    """Tests for TaskStorage.mark_complete() method."""

    def test_mark_complete_sets_status_true(self) -> None:
        """Test mark_complete() sets is_complete to True."""
        storage = TaskStorage()
        task = storage.add("Complete me")
        assert task.is_complete is False

        result = storage.mark_complete(task.id)

        assert result is True
        assert task.is_complete is True

    def test_mark_complete_nonexistent_task_raises_error(self) -> None:
        """Test mark_complete() raises TaskNotFoundError for non-existent ID."""
        storage = TaskStorage()

        with pytest.raises(TaskNotFoundError):
            storage.mark_complete(999)


class TestTaskStorageMarkIncomplete:
    """Tests for TaskStorage.mark_incomplete() method."""

    def test_mark_incomplete_sets_status_false(self) -> None:
        """Test mark_incomplete() sets is_complete to False."""
        storage = TaskStorage()
        task = storage.add("Mark incomplete")
        task.is_complete = True  # Simulate completing it first

        result = storage.mark_incomplete(task.id)

        assert result is True
        assert task.is_complete is False

    def test_mark_incomplete_nonexistent_task_raises_error(self) -> None:
        """Test mark_incomplete() raises TaskNotFoundError for non-existent ID."""
        storage = TaskStorage()

        with pytest.raises(TaskNotFoundError):
            storage.mark_incomplete(999)


class TestTaskStorageGetAll:
    """Tests for TaskStorage.get_all() method."""

    def test_get_all_returns_empty_list_for_empty_storage(self) -> None:
        """Test get_all() returns empty list when no tasks exist."""
        storage = TaskStorage()

        result = storage.get_all()

        assert result == []

    def test_get_all_returns_all_tasks(self) -> None:
        """Test get_all() returns all tasks."""
        storage = TaskStorage()
        task1 = storage.add("Task 1")
        task2 = storage.add("Task 2")
        task3 = storage.add("Task 3")

        result = storage.get_all()

        assert len(result) == 3
        ids = [t.id for t in result]
        assert ids == [1, 2, 3]

    def test_get_all_returns_tasks_sorted_by_created_at(self) -> None:
        """Test get_all() returns tasks in FIFO order."""
        import time
        storage = TaskStorage()

        task1 = storage.add("First")
        time.sleep(0.001)  # Ensure different timestamp
        task2 = storage.add("Second")
        time.sleep(0.001)
        task3 = storage.add("Third")

        result = storage.get_all()

        # Tasks should be ordered by creation time
        assert result[0].id == 1
        assert result[1].id == 2
        assert result[2].id == 3
