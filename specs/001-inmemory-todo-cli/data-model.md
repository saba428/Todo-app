# Data Model: In-Memory Todo CLI

**Feature**: 001-inmemory-todo-cli
**Based on**: `spec.md` requirements

## Task Entity

### Definition

```python
from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Task:
    """Represents a single todo item."""
    id: int
    description: str
    is_complete: bool = False
    created_at: datetime = field(default_factory=datetime.now)
```

### Field Specifications

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | int | 1 ≤ value, unique, sequential | Unique identifier assigned at creation |
| `description` | str | 1 ≤ length ≤ 1000 characters | The task text content |
| `is_complete` | bool | default: False | Completion status toggle |
| `created_at` | datetime | auto-set on creation | Timestamp for ordering |

### Validation Rules

1. **ID Assignment**:
   - Starts at 1
   - Increments by 1 for each new task
   - Never reused after deletion
   - Assigned by storage layer, not user input

2. **Description Validation**:
   - Cannot be empty (after strip check at CLI layer)
   - Maximum 1000 characters
   - Leading/trailing whitespace preserved

3. **Status Transitions**:
   - `False` → `True` via mark_complete()
   - `True` → `False` via mark_incomplete()

## TaskStorage Entity

### Definition

```python
from typing import Dict, List, Optional

class TaskStorage:
    """In-memory storage for tasks with O(1) access by ID."""

    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, description: str) -> Task:
        """Create new task with sequential ID."""

    def get(self, task_id: int) -> Optional[Task]:
        """Retrieve task by ID. Returns None if not found."""

    def get_all(self) -> List[Task]:
        """Return all tasks ordered by creation time (FIFO)."""

    def update(self, task_id: int, description: str) -> bool:
        """Update task description. Returns True if successful."""

    def delete(self, task_id: int) -> bool:
        """Delete task by ID. Returns True if successful."""

    def mark_complete(self, task_id: int) -> bool:
        """Mark task as complete. Returns True if successful."""

    def mark_incomplete(self, task_id: int) -> bool:
        """Mark task as incomplete. Returns True if successful."""

    @property
    def count(self) -> int:
        """Return total number of tasks."""
```

### Storage Properties

| Property | Value |
|----------|-------|
| Data Structure | `Dict[int, Task]` for O(1) lookup |
| ID Counter | Integer starting at 1 |
| Session Lifetime | Single application run |
| Persistence | None (in-memory only) |

### Internal Methods

| Method | Behavior |
|--------|----------|
| `_generate_id()` | Returns `self._next_id` and increments |
| `_validate_exists(task_id)` | Raises `TaskNotFoundError` if not found |
| `_validate_description(description)` | Raises `EmptyDescriptionError` if empty |

## Error Classes

### Custom Exceptions

```python
class TodoError(Exception):
    """Base exception for todo application errors."""
    pass

class TaskNotFoundError(TodoError):
    """Raised when task ID does not exist."""
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found.")

class EmptyDescriptionError(TodoError):
    """Raised when description is empty."""
    pass

class InvalidInputError(TodoError):
    """Raised when input cannot be parsed."""
    pass
```

## Data Flow

### Add Task Flow

```
User Input → CLI Validation → Storage.add() → Task Created → Return Task
```

### View Tasks Flow

```
User Request → Storage.get_all() → List[Task] → Sort by created_at → Display
```

### Update Task Flow

```
User Input + ID → Storage.get() (validate exists) → Update Description → Save
```

### Delete Task Flow

```
User Input + ID → Storage.delete() → Remove from _tasks dict → Return Success
```

### Toggle Status Flow

```
User Input + ID → Storage.get() (validate exists) → Flip is_complete → Save
```

## Constraints Summary

- **No Database**: All data in Python memory
- **No File I/O**: No serialization or persistence
- **No Network**: Local execution only
- **Single User**: No concurrency concerns
- **Single Session**: Data lost on exit
