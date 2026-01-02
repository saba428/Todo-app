# Quickstart: In-Memory Todo CLI

**Feature**: 001-inmemory-todo-cli
**Prerequisites**: Python 3.11+

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd evolution-of-todo

# Navigate to source directory
cd src
```

## Running the Application

```bash
# Run with Python directly
python -m todo

# Or using the entry point (if configured)
python __main__.py
```

## First Run

When you run the application, you should see:

```
=== Todo Application ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

Enter your choice (1-7):
```

## Usage Walkthrough

### Adding Your First Task

```
Enter your choice (1-7): 1
Enter task description: Buy groceries
Task added successfully! (ID: 1)
```

### Viewing Your Tasks

```
Enter your choice (1-7): 2
=== Your Tasks ===
ID | Status       | Description
1  | [ ] Incomplete | Buy groceries

Total: 1 task
```

### Completing a Task

```
Enter your choice (1-7): 5
Enter task ID to mark complete: 1
Task marked as complete!
```

### Viewing Completed Task

```
Enter your choice (1-7): 2
=== Your Tasks ===
ID | Status       | Description
1  | [x] Complete   | Buy groceries

Total: 1 task
```

### Updating a Task

```
Enter your choice (1-7): 3
Enter task ID to update: 1
Enter new description: Buy groceries and household items
Task updated successfully!
```

### Deleting a Task

```
Enter your choice (1-7): 4
Enter task ID to delete: 1
Task deleted successfully!
```

## Exiting the Application

```
Enter your choice (1-7): 7
```

**Note**: All data is lost when you exit. This is expected behavior for Phase I.

## Testing

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=todo --cov-report=term-missing

# Run specific test file
pytest tests/unit/test_models.py -v
```

## Project Structure

```
src/
├── todo/
│   ├── __init__.py
│   ├── models.py      # Task dataclass
│   ├── storage.py     # TaskStorage class
│   └── service.py     # Business logic
├── __main__.py        # Entry point
└── tests/
    └── unit/
        ├── test_models.py
        ├── test_storage.py
        └── test_service.py
```

## Common Issues

| Issue | Solution |
|-------|----------|
| "python not found" | Ensure Python 3.11+ is installed and in PATH |
| "No module named todo" | Run from repository root with `python -m todo` |
| Input not being read | Ensure terminal/console supports standard input |

## Next Steps

After completing Phase I, the application will:
- Phase II: Add web interface (Next.js)
- Phase III: Add persistence (PostgreSQL via Neon DB)
- Phase IV: Add AI features
- Phase V: Add multi-user support
