"""Main entry point for the Todo CLI application."""

import sys
from typing import Optional

from todo.models import (
    TodoError,
    TaskNotFoundError,
    EmptyDescriptionError,
    InvalidInputError,
    Task,
)
from todo.service import TodoService


def main() -> None:
    """Run the Todo application."""
    service = TodoService()

    print("=== Todo Application ===")

    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == 7:
            handle_exit()
            break

        route_choice(service, choice)


def display_menu() -> None:
    """Display the main menu."""
    print()
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Mark Task Incomplete")
    print("7. Exit")
    print()


def get_menu_choice() -> int:
    """Get and validate menu choice from user.

    Returns:
        The validated menu choice (1-7).

    Raises:
        InvalidInputError: If input is not a valid integer in range.
    """
    while True:
        try:
            choice_str = input("Enter your choice (1-7): ").strip()
            choice = int(choice_str)

            if 1 <= choice <= 7:
                return choice

            print("Error: Please enter a number between 1 and 7.")
        except ValueError:
            print("Error: Invalid input. Please enter a number.")


def route_choice(service: TodoService, choice: int) -> None:
    """Route the menu choice to the appropriate handler.

    Args:
        service: The TodoService instance.
        choice: The menu choice (1-6).
    """
    handlers = {
        1: handle_add,
        2: handle_view,
        3: handle_update,
        4: handle_delete,
        5: handle_mark_complete,
        6: handle_mark_incomplete,
    }

    handler = handlers.get(choice)
    if handler:
        handler(service)


def handle_add(service: TodoService) -> None:
    """Handle Add Task menu option."""
    description = input("Enter task description: ")

    try:
        task = service.add_task(description)
        print(f"Task added successfully! (ID: {task.id})")
    except EmptyDescriptionError:
        print("Error: Description cannot be empty.")


def handle_view(service: TodoService) -> None:
    """Handle View Tasks menu option."""
    tasks = service.get_all_tasks()

    if not tasks:
        print("=== Your Tasks ===")
        print("No tasks yet. Add a task to get started!")
        return

    print("=== Your Tasks ===")
    print("ID | Status       | Description")
    for task in tasks:
        status_mark = "x" if task.is_complete else " "
        status_text = "Complete" if task.is_complete else "Incomplete"
        print(f"{task.id:<3} | [{status_mark}] {status_text:<11} | {task.description}")

    print()
    print(f"Total: {len(tasks)} task(s)")


def handle_update(service: TodoService) -> None:
    """Handle Update Task menu option."""
    task_id = get_valid_task_id(service)
    if task_id is None:
        return

    description = input("Enter new description: ")

    try:
        success = service.update_task(task_id, description)
        if success:
            print("Task updated successfully!")
    except TaskNotFoundError:
        print(f"Error: Task with ID {task_id} not found.")
    except EmptyDescriptionError:
        print("Error: Description cannot be empty.")


def handle_delete(service: TodoService) -> None:
    """Handle Delete Task menu option."""
    task_id = get_valid_task_id(service)
    if task_id is None:
        return

    try:
        success = service.delete_task(task_id)
        if success:
            print("Task deleted successfully!")
    except TaskNotFoundError:
        print(f"Error: Task with ID {task_id} not found.")


def handle_mark_complete(service: TodoService) -> None:
    """Handle Mark Complete menu option."""
    task_id = get_valid_task_id(service)
    if task_id is None:
        return

    try:
        success = service.mark_task_complete(task_id)
        if success:
            print("Task marked as complete!")
    except TaskNotFoundError:
        print(f"Error: Task with ID {task_id} not found.")


def handle_mark_incomplete(service: TodoService) -> None:
    """Handle Mark Incomplete menu option."""
    task_id = get_valid_task_id(service)
    if task_id is None:
        return

    try:
        success = service.mark_task_incomplete(task_id)
        if success:
            print("Task marked as incomplete!")
    except TaskNotFoundError:
        print(f"Error: Task with ID {task_id} not found.")


def handle_exit() -> None:
    """Handle Exit menu option."""
    print("Goodbye!")


def get_valid_task_id(service: TodoService) -> Optional[int]:
    """Get a valid task ID from user input.

    Args:
        service: The TodoService instance.

    Returns:
        The task ID if valid, None if input was invalid.
    """
    task_id_str = input("Enter task ID: ").strip()

    try:
        task_id = int(task_id_str)
        return task_id
    except ValueError:
        print("Error: Invalid input. Please enter a number.")
        return None


if __name__ == "__main__":
    main()
