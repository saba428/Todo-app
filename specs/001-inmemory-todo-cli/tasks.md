---
description: "Task list for Phase I In-Memory Todo CLI implementation"
---

# Tasks: In-Memory Todo CLI

**Input**: Design documents from `specs/001-inmemory-todo-cli/`
**Prerequisites**: plan.md (required), spec.md (required)

## Format: `[ID] [P?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions

## Path Conventions

- Single project: `src/`, `tests/` at repository root
- Paths assume single project structure per plan.md

---

## Phase 1: Project Setup

**Purpose**: Initialize project structure and configuration

- [X] T001 Create project directory structure per plan.md
- [X] T002 [P] Create src/todo/__init__.py
- [X] T003 [P] Create src/__init__.py
- [X] T004 [P] Create tests/unit/__init__.py
- [X] T005 [P] Create pyproject.toml with Python 3.11+ requirement and pytest dependency

**Checkpoint**: Project structure ready

---

## Phase 2: Task Data Model

**Purpose**: Define Task entity and exceptions per data-model.md

**References**: plan.md (Data Model section), data-model.md (Task Entity)

- [X] T006 Create src/todo/models.py with Task dataclass
  - Fields: id (int), description (str), is_complete (bool), created_at (datetime)
  - Include dataclass imports and field defaults

- [X] T007 Create custom exception classes in src/todo/models.py
  - TodoError (base class)
  - TaskNotFoundError
  - EmptyDescriptionError
  - InvalidInputError

- [X] T008 Write unit tests for Task dataclass in tests/unit/test_models.py
  - Test Task creation with default is_complete=False
  - Test Task with all fields specified
  - Test Task equality and inequality

**Checkpoint**: Task model complete and tested

---

## Phase 3: In-Memory Storage

**Purpose**: Implement TaskStorage class for CRUD operations per data-model.md

**References**: plan.md (Storage Entity), data-model.md (TaskStorage Entity)

- [X] T009 Create src/todo/storage.py with TaskStorage class
  - __init__ with _tasks dict and _next_id counter
  - add(description) -> Task method
  - get(task_id) -> Optional[Task] method
  - get_all() -> List[Task] method

- [X] T010 Implement update, delete, mark_complete, mark_incomplete methods in TaskStorage
  - update(task_id, description) -> bool
  - delete(task_id) -> bool
  - mark_complete(task_id) -> bool
  - mark_incomplete(task_id) -> bool

- [X] T011 Add internal validation methods to TaskStorage
  - _validate_exists(task_id) helper
  - _validate_description(description) helper

- [X] T012 Write unit tests for TaskStorage in tests/unit/test_storage.py
  - Test add() creates task with sequential ID
  - Test get() returns None for non-existent ID
  - Test update() modifies description
  - Test delete() removes task
  - Test mark_complete() and mark_incomplete() toggle status
  - Test ID preservation after deletion

**Checkpoint**: Storage layer complete and tested

---

## Phase 4: Service Layer

**Purpose**: Implement business logic layer separating CLI from storage

**References**: plan.md (Application Layers)

- [X] T013 Create src/todo/service.py with TodoService class
  - Depends on TaskStorage for all operations
  - Provides clean API for CLI layer

- [X] T014 Write unit tests for TodoService in tests/unit/test_service.py
  - Test all CRUD operations through service layer
  - Test error propagation from storage layer

**Checkpoint**: Service layer complete and tested

---

## Phase 5: CLI Menu and Application Loop

**Purpose**: Implement main application entry point and menu system

**References**: plan.md (CLI Control Flow), contracts/cli-commands.md

- [X] T015 Create src/__main__.py as application entry point
  - Import TodoService
  - Define main() function
  - Implement menu display function per contracts/cli-commands.md

- [X] T016 Implement get_menu_choice() function in __main__.py
  - Display menu options 1-7
  - Validate user input is numeric and in range
  - Return validated choice

- [X] T017 Implement main application loop in __main__.py
  - while True loop
  - Display menu → get choice → route to handler → repeat
  - Exit on choice '7'

- [X] T018 Write integration test for CLI loop in tests/
  - Test menu displays correctly
  - Test invalid input handling
  - Test exit on '7'

**Checkpoint**: Application shell complete

---

## Phase 6: Add Task Functionality

**Purpose**: Implement menu option 1 - Add Task

**References**: spec.md (User Story 1), contracts/cli-commands.md (Command 1)

- [X] T019 Implement handle_add() function in __main__.py
  - Prompt for task description
  - Validate non-empty input
  - Call TodoService.add()
  - Display success message with ID

- [X] T020 Add error handling in handle_add() for EmptyDescriptionError
  - Display: "Error: Description cannot be empty."
  - Return to menu (no crash)

- [X] T021 Write integration test for Add Task
  - Add task with valid description → verify added
  - Add task with empty description → verify error message

**Checkpoint**: Add Task complete

---

## Phase 7: View Task List Functionality

**Purpose**: Implement menu option 2 - View Tasks

**References**: spec.md (User Story 2), contracts/cli-commands.md (Command 2)

- [X] T022 Implement handle_view() function in __main__.py
  - Call TodoService.get_all()
  - Format and display tasks per contracts format
  - Show empty state message when no tasks

- [X] T023 Write integration test for View Tasks
  - View empty list → verify empty message
  - View with tasks → verify all tasks displayed with correct format

**Checkpoint**: View Tasks complete

---

## Phase 8: Update Task Functionality

**Purpose**: Implement menu option 3 - Update Task

**References**: spec.md (User Story 3), contracts/cli-commands.md (Command 3)

- [X] T024 Implement handle_update() function in __main__.py
  - Prompt for task ID (validate numeric)
  - Prompt for new description
  - Call TodoService.update()
  - Display success message

- [X] T025 Add error handling in handle_update()
  - InvalidInputError → "Error: Invalid input. Please enter a number."
  - TaskNotFoundError → "Error: Task with ID X not found."
  - EmptyDescriptionError → "Error: Description cannot be empty."

- [X] T026 Write integration test for Update Task
  - Update existing task → verify description changed
  - Update non-existent ID → verify error message
  - Update with empty description → verify error message

**Checkpoint**: Update Task complete

---

## Phase 9: Delete Task Functionality

**Purpose**: Implement menu option 4 - Delete Task

**References**: spec.md (User Story 4), contracts/cli-commands.md (Command 4)

- [X] T027 Implement handle_delete() function in __main__.py
  - Prompt for task ID (validate numeric)
  - Call TodoService.delete()
  - Display success message

- [X] T028 Add error handling in handle_delete()
  - InvalidInputError → "Error: Invalid input. Please enter a number."
  - TaskNotFoundError → "Error: Task with ID X not found."

- [X] T029 Write integration test for Delete Task
  - Delete existing task → verify task removed
  - Delete non-existent ID → verify error message
  - Verify remaining task IDs unchanged

**Checkpoint**: Delete Task complete

---

## Phase 10: Mark Complete/Incomplete

**Purpose**: Implement menu options 5 and 6 - Status Toggle

**References**: spec.md (User Story 5), contracts/cli-commands.md (Commands 5, 6)

- [X] T030 Implement handle_mark_complete() in __main__.py
  - Prompt for task ID (validate numeric)
  - Call TodoService.mark_complete()
  - Display success message

- [X] T031 Implement handle_mark_incomplete() in __main__.py
  - Prompt for task ID (validate numeric)
  - Call TodoService.mark_incomplete()
  - Display success message

- [X] T032 Add error handling for both functions
  - InvalidInputError → "Error: Invalid input. Please enter a number."
  - TaskNotFoundError → "Error: Task with ID X not found."

- [X] T033 Write integration test for status toggling
  - Mark incomplete task complete → verify status change
  - Mark complete task incomplete → verify status change
  - View tasks → verify status displayed correctly

**Checkpoint**: Status toggle complete

---

## Phase 11: Input Validation & Error Handling

**Purpose**: Consolidate and enhance error handling across all commands

**References**: spec.md (Error Cases), contracts/cli-commands.md (General Error Messages)

- [X] T034 Create reusable input validation utilities in __main__.py
  - get_valid_task_id() helper
  - get_non_empty_description() helper

- [X] T035 Refactor all handlers to use shared validation utilities

- [X] T036 Write comprehensive error handling tests
  - Test all error messages appear correctly
  - Test application continues after errors
  - Test no exceptions leak to user

**Checkpoint**: Error handling complete

---

## Phase 12: Application Startup and Exit

**Purpose**: Finalize startup/exit flow and polish

**References**: contracts/cli-commands.md (Command 7)

- [X] T037 Implement handle_exit() in __main__.py
  - Display: "Goodbye!"
  - Exit application cleanly

- [X] T038 Add startup banner display at application start
  - Show: "=== Todo Application ==="

- [X] T039 Write end-to-end integration test
  - Full workflow: add → view → update → complete → view → delete
  - Verify all messages and behavior correct

**Checkpoint**: Application complete

---

## Phase 13: Final Validation

**Purpose**: Verify all requirements met and code quality

- [X] T040 Run full test suite with pytest
- [X] T041 Run linting with ruff (configured in pyproject.toml)
- [X] T042 Run type checking with mypy
- [X] T043 Verify all spec.md requirements covered by tests
- [X] T044 Validate quickstart.md instructions work correctly

**Checkpoint**: Ready for merge

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Model (Phase 2)**: Depends on Setup - BLOCKS storage
- **Storage (Phase 3)**: Depends on Model - BLOCKS service
- **Service (Phase 4)**: Depends on Storage - BLOCKS CLI handlers
- **CLI Shell (Phase 5)**: Depends on Service - enables feature work
- **Features (Phases 6-10)**: All depend on CLI Shell
- **Validation (Phase 11)**: Depends on Features complete
- **Polish (Phase 12)**: Depends on Validation complete
- **Final (Phase 13)**: Depends on all previous phases

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- Model tests (T008) can run in parallel with Storage implementation (T009)
- Service tests (T014) can run in parallel with CLI handlers
- Individual handler implementations (T019, T022, T024, T027, T030) can run in parallel

---

## Implementation Strategy

### Sequential Path (minimum)

1. Complete Phase 1: Setup
2. Complete Phase 2: Model
3. Complete Phase 3: Storage
4. Complete Phase 4: Service
5. Complete Phase 5: CLI Shell
6. Complete Phase 6-10: Feature handlers (in order or parallel)
7. Complete Phase 11: Validation
8. Complete Phase 12: Polish
9. Complete Phase 13: Final validation → **MVP Complete**

### Notes

- [P] tasks = different files, no dependencies
- Commit after each phase completion
- Stop at any checkpoint to validate independently
- Avoid vague tasks - each has clear output and test verification
