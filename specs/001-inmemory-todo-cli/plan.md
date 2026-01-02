# Implementation Plan: In-Memory Todo CLI

**Branch**: `001-inmemory-todo-cli` | **Date**: 2026-01-02 | **Spec**: `specs/001-inmemory-todo-cli/spec.md`
**Input**: Phase I specification for in-memory Python console application

## Summary

Phase I delivers a single-user, in-memory Python console application for task management. The application provides CRUD operations (Create, Read, Update, Delete) plus status toggling for tasks. All data persists only for the duration of a single application session - no persistence beyond runtime.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: Standard library only (no external dependencies required)
**Storage**: In-memory Python data structures (list/dict)
**Testing**: pytest (standard library unittest also acceptable)
**Target Platform**: Any system with Python 3.11+ installed
**Project Type**: Single console application
**Performance Goals**: Sub-second response for all operations
**Constraints**: No databases, no files, no web frameworks, no external services
**Scale/Scope**: Single user, maximum ~1000 tasks expected per session

## Constitution Check

*GATE: Must pass before implementation begins*

- [x] **Principle I (Spec-Driven Development)**: Plan derived strictly from approved spec
- [x] **Principle II (Agent Behavior Rules)**: No new features introduced, only implementation approach
- [x] **Principle III (Phase Governance)**: Phase I scope only, no future-phase concepts
- [x] **Principle IV (Clean Architecture)**: Clear separation of concerns designed
- [x] **Principle V (Observability)**: Error messages defined, logging not required for CLI

## Project Structure

### Documentation (this feature)

```text
specs/001-inmemory-todo-cli/
├── plan.md              # This file
├── spec.md              # Feature specification
├── data-model.md        # Entity definitions
├── quickstart.md        # Running the application
└── contracts/           # User interaction contracts
    └── cli-commands.md  # Command specifications
```

### Source Code (repository root)

```text
src/
├── todo/
│   ├── __init__.py
│   ├── models.py        # Task dataclass
│   ├── storage.py       # In-memory task storage
│   └── service.py       # Business logic
└── __main__.py          # Entry point

tests/
├── unit/
│   ├── test_models.py
│   ├── test_storage.py
│   └── test_service.py
└── __init__.py
```

**Structure Decision**: Single Python package `todo/` with clear separation between models, storage, and business logic. This follows clean architecture principles while remaining simple for a single-file console app.

## Complexity Tracking

> N/A - No constitution violations requiring justification

## High-Level Architecture

### Application Layers

```
┌─────────────────────────────────┐
│         CLI Interface           │  (menu loop, input/output)
│         (__main__.py)           │
└───────────────┬─────────────────┘
                │
                ▼
┌─────────────────────────────────┐
│        Service Layer            │  (business logic)
│         (service.py)            │
└───────────────┬─────────────────┘
                │
                ▼
┌─────────────────────────────────┐
│       Storage Layer             │  (in-memory data)
│         (storage.py)            │
└───────────────┬─────────────────┘
                │
                ▼
┌─────────────────────────────────┐
│         Task Model              │  (data structure)
│         (models.py)             │
└─────────────────────────────────┘
```

### Key Design Decisions

1. **Single Source of Truth**: `TaskStorage` class holds all task data in memory
2. **Separation of Concerns**: CLI handles user interaction, Service handles logic, Storage handles data
3. **ID Generation**: Sequential integer starting at 1, never reused
4. **Stateless Design**: Each operation is independent, no session state beyond task list

## Data Model

### Task Entity

```python
@dataclass
class Task:
    id: int                          # Unique identifier (1-based, sequential)
    description: str                 # Task text (1-1000 characters)
    is_complete: bool = False        # Completion status
    created_at: datetime = field(default_factory=datetime.now)  # Creation timestamp
```

### Storage Entity

```python
class TaskStorage:
    _tasks: Dict[int, Task]          # Maps ID -> Task for O(1) lookup
    _next_id: int = 1                # Counter for next ID assignment

    def add(description: str) -> Task
    def get(id: int) -> Task | None
    def get_all() -> List[Task]
    def update(id: int, description: str) -> bool
    def delete(id: int) -> bool
    def mark_complete(id: int) -> bool
    def mark_incomplete(id: int) -> bool
```

## CLI Control Flow

### Main Menu Loop

```
while True:
    display_menu()
    choice = get_user_input()
    if choice == '7': break
    route_to_handler(choice)
```

### Input Handling Strategy

- All numeric inputs validated before processing
- Non-numeric input triggers error message and re-prompt
- Empty strings rejected with descriptive error
- Input stripped of leading/trailing whitespace (preserved in task description)

### Command Routing

| Choice | Operation | Handler Method |
|--------|-----------|----------------|
| 1 | Add Task | `handle_add()` |
| 2 | View Tasks | `handle_view()` |
| 3 | Update Task | `handle_update()` |
| 4 | Delete Task | `handle_delete()` |
| 5 | Mark Complete | `handle_mark_complete()` |
| 6 | Mark Incomplete | `handle_mark_incomplete()` |
| 7 | Exit | N/A (loop break) |

## Error Handling Strategy

### Error Categories

| Error Type | Input Cause | User Message |
|------------|-------------|--------------|
| TaskNotFoundError | Non-existent ID | "Error: Task with ID X not found." |
| EmptyDescriptionError | Empty/whitespace input | "Error: Description cannot be empty." |
| InvalidInputError | Non-numeric ID | "Error: Invalid input. Please enter a number." |
| EmptyListError | View on empty list | "Error: Task list is empty." |

### Error Handling Approach

1. **Validation at input boundary**: Reject invalid input immediately
2. **Business logic errors**: Caught and displayed with user-friendly messages
3. **No exceptions to user**: All errors converted to descriptive messages
4. **Graceful continuation**: Application continues after errors (no crash)

## User Interface Specifications

### Menu Display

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

### Task List Display Format

```
=== Your Tasks ===
ID | Status       | Description
1  | [ ] Incomplete | Buy groceries
2  | [x] Complete   | Call dentist

Total: 2 tasks
```

### Confirmation Messages

- Add: "Task added successfully! (ID: X)"
- Update: "Task updated successfully!"
- Delete: "Task deleted successfully!"
- Mark Complete: "Task marked as complete!"
- Mark Incomplete: "Task marked as incomplete!"

## Quality Assurance

### Testing Strategy

1. **Unit Tests** (pytest):
   - Task dataclass creation and defaults
   - Storage CRUD operations
   - Service business logic
   - Input validation

2. **Integration Tests**:
   - Full user journey tests (add → view → update → complete → delete)
   - Error path tests (invalid ID, empty list scenarios)

### Code Quality Gates

- Linting: ruff (configured for Python 3.11)
- Type Checking: mypy (strict mode)
- Test Coverage: Minimum 80% for business logic
- Docstrings: Required for all public functions/classes

## Implementation Order

1. **Phase 1**: Create project structure and `__main__.py` entry point
2. **Phase 2**: Implement `Task` dataclass in `models.py`
3. **Phase 3**: Implement `TaskStorage` class in `storage.py`
4. **Phase 4**: Implement service layer in `service.py`
5. **Phase 5**: Implement CLI handlers and menu loop in `__main__.py`
6. **Phase 6**: Write unit tests
7. **Phase 7**: Write integration tests
8. **Phase 8**: Code review and final validation

## Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Memory leak from growing task list | Low - single session only | N/A - acceptable for Phase I |
| Input buffer issues | Low | Python input() handles this |
| Unicode/special characters | Low | Python 3 strings are Unicode by default |

## Follow-Up Decisions

No decisions requiring architectural documentation. All choices are straightforward CRUD operations with no trade-offs significant enough for an ADR.
