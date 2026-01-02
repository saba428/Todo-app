# CLI Command Contracts

**Feature**: 001-inmemory-todo-cli
**Purpose**: Formal specification of user interactions

---

## Command 1: Add Task

### Input Contract

```
Prompt: "Enter task description: "
Expected: Non-empty string (1-1000 chars)
Validation: Leading/trailing whitespace stripped for empty check only
```

### Output Contract

**Success**:
```
Task added successfully! (ID: {task_id})
```

**Error - Empty Description**:
```
Error: Description cannot be empty.
```

### State Change

- New `Task` created with sequential ID
- Added to in-memory storage
- Task count increases by 1

---

## Command 2: View Tasks

### Input Contract

```
Prompt: None (menu selection already made)
Expected: N/A
```

### Output Contract

**Success - Tasks Exist**:
```
=== Your Tasks ===
ID | Status       | Description
{ID}  | [{mark}] {status} | {description}
...
Total: {count} task(s)
```

Where:
- `{mark}` = `x` if complete, ` ` (space) if incomplete
- `{status}` = "Complete" or "Incomplete"

**Success - Empty List**:
```
=== Your Tasks ===
No tasks yet. Add a task to get started!
```

### State Change

- None (read-only operation)

---

## Command 3: Update Task

### Input Contract

```
Prompt 1: "Enter task ID to update: "
Expected: Integer corresponding to existing task

Prompt 2: "Enter new description: "
Expected: Non-empty string (1-1000 chars)
```

### Output Contract

**Success**:
```
Task updated successfully!
```

**Error - Task Not Found**:
```
Error: Task with ID {ID} not found.
```

**Error - Invalid ID**:
```
Error: Invalid input. Please enter a number.
```

**Error - Empty Description**:
```
Error: Description cannot be empty.
```

### State Change

- Task description updated
- Task ID preserved
- Timestamps unchanged

---

## Command 4: Delete Task

### Input Contract

```
Prompt: "Enter task ID to delete: "
Expected: Integer corresponding to existing task
```

### Output Contract

**Success**:
```
Task deleted successfully!
```

**Error - Task Not Found**:
```
Error: Task with ID {ID} not found.
```

**Error - Invalid ID**:
```
Error: Invalid input. Please enter a number.
```

### State Change

- Task removed from storage
- Task count decreases by 1
- Remaining task IDs unchanged

---

## Command 5: Mark Task Complete

### Input Contract

```
Prompt: "Enter task ID to mark complete: "
Expected: Integer corresponding to existing task
```

### Output Contract

**Success**:
```
Task marked as complete!
```

**Error - Task Not Found**:
```
Error: Task with ID {ID} not found.
```

**Error - Invalid ID**:
```
Error: Invalid input. Please enter a number.
```

### State Change

- Task `is_complete` set to `True`
- Other fields unchanged

---

## Command 6: Mark Task Incomplete

### Input Contract

```
Prompt: "Enter task ID to mark incomplete: "
Expected: Integer corresponding to existing task
```

### Output Contract

**Success**:
```
Task marked as incomplete!
```

**Error - Task Not Found**:
```
Error: Task with ID {ID} not found.
```

**Error - Invalid ID**:
```
Error: Invalid input. Please enter a number.
```

### State Change

- Task `is_complete` set to `False`
- Other fields unchanged

---

## Command 7: Exit

### Input Contract

```
Prompt: None
Expected: Menu selection '7'
```

### Output Contract

```
Goodbye!
```

### State Change

- Application terminates
- **All in-memory data lost** (expected behavior)

---

## General Error Messages

| Scenario | Message |
|----------|---------|
| Non-numeric ID input | `Error: Invalid input. Please enter a number.` |
| Task not found | `Error: Task with ID {ID} not found.` |
| Empty description | `Error: Description cannot be empty.` |
| Empty list operation | `Error: Task list is empty.` |

---

## Input Validation Rules

### Task ID
- Must be parseable as integer
- Must exist in storage
- Positive integer (1+)

### Task Description
- Minimum: 1 non-whitespace character
- Maximum: 1000 characters
- Leading/trailing whitespace preserved
