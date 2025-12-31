# Data Model: Phase I - Basic Todo CLI

**Feature**: Phase I - Basic Todo CLI
**Date**: 2025-12-29
**Purpose**: Define data entities, fields, validation rules, and state transitions

## Entity: Task

### Overview

The `Task` entity represents a single todo item in the user's task list. It is the core domain entity for Phase I.

### Fields

| Field | Type | Constraints | Description |
|-------|------|------------|-------------|
| id | int | Positive integer starting from 1, unique, never reused | Sequential identifier assigned at creation time |
| description | str | Non-empty after trimming, max 500 characters | User-provided text describing the task |
| completed | bool | Must be True or False | Completion status indicating if task is done |

### Field Definitions

#### id

**Type**: int
**Constraints**:
- Must be a positive integer (1, 2, 3, ...)
- Unique across all tasks
- Never reused even after task deletion
- Assigned sequentially starting from 1
- Immutable after assignment

**Validation Rules**:
- Generated automatically by TaskManager
- Not user-provided
- Valid: 1, 2, 3, 100, 999
- Invalid: 0, -1, 1.5 (non-integer), None

**Example Values**:
- Valid: 1, 5, 42, 999
- Invalid: 0, -5, "abc", 1.5

#### description

**Type**: str
**Constraints**:
- Non-empty after stripping leading/trailing whitespace
- Maximum 500 characters
- Printable characters only (ASCII or UTF-8)
- Case-sensitive as entered

**Validation Rules**:
- Must not be empty string or whitespace-only after strip()
- Length <= 500 characters
- Must be printable (no control characters except newline, tab)
- Strip leading/trailing whitespace before storage

**Example Values**:
- Valid: "Buy groceries", "  Call client  ", "Complete project proposal"
- Invalid: "" (empty), "   " (whitespace only), 501+ characters

#### completed

**Type**: bool
**Constraints**:
- Must be True or False only
- False (incomplete) is default at creation
- Can toggle between True and False

**Validation Rules**:
- Must be boolean value
- No other types allowed
- Default: False (incomplete)

**Example Values**:
- Valid: True (complete), False (incomplete)
- Invalid: None, "complete", 1, 0

### Entity Representation

```python
@dataclass
class Task:
    id: int
    description: str
    completed: bool

    def __post_init__(self):
        # Validation in post-init ensures data integrity
        if self.id < 1:
            raise ValueError("Task ID must be positive integer")
        if not self.description.strip():
            raise ValueError("Task description cannot be empty")
        if len(self.description) > 500:
            raise ValueError("Task description too long (max 500 characters)")
        # Strip leading/trailing whitespace
        self.description = self.description.strip()
```

## State Transitions

### Task Completion Lifecycle

Tasks have two states: Incomplete (False) and Complete (True).

```
                Create
                  │
                  ▼
          ┌──────────────┐
          │  Incomplete  │ (default)
          └──────┬───────┘
                 │
    Mark Complete │ │ Mark Incomplete
                 ▼ ▼
          ┌──────────────┐
          │   Complete    │
          └──────────────┘
```

### Valid Transitions

| From State | To State | Trigger | Notes |
|-----------|-----------|---------|--------|
| (creation) | Incomplete | Task creation | Default state |
| Incomplete | Complete | User selects "Mark Complete" | Toggle status |
| Complete | Incomplete | User selects "Mark Incomplete" | Toggle status |

### Invalid Transitions

None - all transitions between Incomplete and Complete are valid. Task can be toggled any number of times.

## Relationships

### Task and TaskManager

- TaskManager owns zero or more Tasks
- Tasks have no relationships to each other
- Tasks are independent entities
- No cascading delete (delete is independent)

### Task and User

- All tasks belong to single user (Phase I scope)
- No user ownership tracking (single user only)
- No sharing or collaboration

## Constraints and Validation Summary

### Entity-Level Constraints

1. **Uniqueness**: ID must be unique across all tasks
2. **Immutability**: ID cannot change after assignment
3. **Completeness**: All fields required (no optional fields)

### Field-Level Constraints

| Field | Constraint | Error Condition |
|-------|------------|----------------|
| id | Must be positive integer | id < 1 |
| description | Non-empty after strip | description.strip() == "" |
| description | Max 500 characters | len(description) > 500 |
| completed | Must be boolean | completed not in {True, False} |

### Business Rules

1. **Sequential IDs**: IDs assigned sequentially 1, 2, 3, ... with no gaps
2. **No ID Reuse**: Deleted tasks' IDs are never reassigned
3. **Creation Order**: Tasks listed in order of creation (by ID)
4. **Default State**: New tasks start as incomplete

## Validation Examples

### Valid Task Examples

```python
Task(id=1, description="Buy groceries", completed=False)
Task(id=2, description="Complete project proposal", completed=True)
Task(id=3, description="Call client about meeting tomorrow", completed=False)
```

### Invalid Task Examples

```python
# Invalid: Negative ID
Task(id=-1, description="Buy groceries", completed=False)
# Error: Task ID must be positive integer

# Invalid: Empty description
Task(id=1, description="   ", completed=False)
# Error: Task description cannot be empty

# Invalid: Description too long
Task(id=1, description="a" * 501, completed=False)
# Error: Task description too long (max 500 characters)

# Invalid: Non-boolean completed
Task(id=1, description="Buy groceries", completed="no")
# Error: completed must be boolean
```

## Data Operations

### Create

- Auto-assign sequential ID from TaskManager.next_id
- Default completed = False
- Validate description non-empty
- Store in TaskManager.tasks list

### Read

- Retrieve by ID via linear search
- Return Task object or raise error if not found
- List all tasks returns copy of task list

### Update

- Update description only (cannot update id or completed directly)
- Must find task by ID first
- Validate new description non-empty
- Update in-place

### Delete

- Find task by ID
- Remove from task list
- No cascade (task independent)
- IDs not reused

### Toggle Status

- Find task by ID
- Toggle completed True/False
- Two separate operations: mark_complete(), mark_incomplete()

## Performance Considerations

### Memory Footprint

- Single Task ~100 bytes (id: 28, description: ~50 avg, completed: 28)
- 1000 tasks ~100KB
- Well within 50MB constraint

### Operation Complexity

| Operation | Complexity | Time (1000 tasks) |
|-----------|------------|-------------------|
| Create | O(1) | <1ms |
| Read by ID | O(n) linear search | <5ms |
| List all | O(n) | <5ms |
| Update | O(n) | <10ms (search + update) |
| Delete | O(n) | <10ms (search + remove) |
| Toggle status | O(n) | <10ms (search + toggle) |

All operations well within 200ms response time constraint.

## Evolution Considerations

### Phase I (Current)

- Single Task entity
- In-memory storage
- No relationships
- No extended fields

### Future Phases (Not for Phase I)

- Phase II+: May add due_date, priority, category fields
- Phase III+: May add relationships (subtasks, projects)
- Phase V+: May add metadata (created_at, updated_at, tags)

### Backward Compatibility

Task structure designed for evolution:
- Adding optional fields won't break Phase I
- Required fields (id, description, completed) stable
- Can extend with additional attributes in future phases

## Constitution Compliance

✅ No database usage - In-memory dataclass only
✅ No files - No serialization or persistence
✅ Clean architecture - Task is pure domain entity
✅ Clear separation of concerns - Task has no business logic or display code
✅ Stateless - Task is immutable after creation (except description updates via manager)
✅ Cloud-native ready - Simple dataclass can be serialized for distributed systems
