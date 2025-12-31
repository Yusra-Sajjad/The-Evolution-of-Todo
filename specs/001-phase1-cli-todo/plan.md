# Implementation Plan: Phase I - Basic Todo CLI

**Branch**: `001-phase1-cli-todo` | **Date**: 2025-12-29 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-phase1-cli-todo/spec.md`

## Summary

In-memory Python console application providing basic todo list management with 5 core operations: Add Task, View Task List, Update Task, Delete Task, and Mark Task Complete/Incomplete. Single-user, menu-driven CLI interface with no persistence beyond runtime. Technical approach uses Python's built-in data structures (list, dict) for task storage, sequential integer IDs, and simple input/output loops for menu interaction.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: Python standard library only (no external dependencies)
**Storage**: In-memory data structures (Python list of dictionaries or objects)
**Testing**: N/A (tests not specified in requirements)
**Target Platform**: Command-line interface (terminal/console on any OS with Python)
**Project Type**: single
**Performance Goals**: Startup under 1 second, all operations complete in under 100ms, support 1000+ tasks in memory
**Constraints**: <200ms response time for all operations, <50MB memory footprint for 1000 tasks, single-session runtime (no restart capability)
**Scale/Scope**: Single user, up to 1000 tasks per session, single-process application, one task list

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Phase I Compliance (Constitution Section: Phase-Specific Constraints)

- ✅ No frontend UI: Console/CLI interface only
- ✅ No distributed systems components: Single-process Python application
- ✅ Basic CRUD operations only: Add, View, Update, Delete, Mark Complete/Incomplete only
- ✅ Single-process Python service: Yes, single process

### Spec-Driven Development (Principle I)

- ✅ Plan derived strictly from approved specification
- ✅ No new features introduced beyond specification
- ✅ Follows workflow: Constitution → Spec → Plan → Tasks → Implement

### Technology Constraints (Principle IV)

- ✅ Backend Language: Python 3.11+
- ✅ No databases used: In-memory storage only
- ✅ No files: No file storage or persistence
- ✅ No web frameworks: Pure console application
- ✅ No external services: Python standard library only

### Agent Behavior Rules (Principle II)

- ✅ No feature invention: Only features from specification implemented
- ✅ No deviation from specification: All requirements aligned

### Phase Governance (Principle III)

- ✅ Strict scoping: Phase I scope only (no Phase II features)
- ✅ No feature leakage: No references to future phases
- ✅ Architecture evolution: Clean architecture foundation for future evolution

### Quality Principles (Principle V)

- ✅ Clean architecture: Separation of data handling, CLI, and validation
- ✅ Clear separation of concerns: Distinct responsibilities for data, display, and user interaction
- ✅ Cloud-native readiness: Single Python executable can be containerized (Docker)
- ✅ Stateless design: Application state in memory, no external dependencies

**RESULT**: All constitution gates PASSED. No violations requiring justification.

## Project Structure

### Documentation (this feature)

```text
specs/001-phase1-cli-todo/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command - N/A for CLI)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── task.py           # Task data class/model
├── services/
│   └── task_manager.py    # Task storage and operations
├── cli/
│   ├── menu.py            # Menu display and navigation
│   └── handlers.py        # Operation handlers for each menu option
└── main.py               # Application entry point

tests/                     # N/A - tests not specified in requirements
```

**Structure Decision**: Single Python project structure with clear separation:
- `models/` - Data structures (Task entity)
- `services/` - Business logic (task storage, CRUD operations)
- `cli/` - User interface (menu, input handling, display)
- `main.py` - Application bootstrap

This separation enables clean architecture and future evolution (e.g., adding API layer in later phases).

## Complexity Tracking

> No constitution violations - no complexity tracking needed

All design choices align with constitution principles. Simplicity maintained through use of Python standard library, single process, and clear separation of concerns.

## Architecture Overview

### High-Level Application Structure

```
┌─────────────────────────────────────┐
│         main.py (Entry Point)     │
│  - Application initialization        │
│  - Main menu loop                │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│         cli/ (Presentation)        │
│  - menu.py: Display main menu     │
│  - handlers.py: User input       │
│    handlers for each option        │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│     services/ (Application)       │
│  - task_manager.py: CRUD ops,     │
│    ID generation, validation       │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│       models/ (Domain)            │
│  - task.py: Task entity with      │
│    ID, description, status        │
└─────────────────────────────────────┘
```

### In-Memory Data Structures

**Task Storage**: List of Task objects (or dicts)
- Python `list` maintains creation order
- Each task indexed by sequential integer ID
- Access via list comprehension or linear search by ID

**Task Entity**:
```python
Task:
  - id: int (1, 2, 3, ...)
  - description: str (non-empty, trimmed)
  - completed: bool (True/False)
```

**Task Manager** maintains:
- `tasks: List[Task]` - all tasks in memory
- `next_id: int` - next task ID to assign (starts at 1)

### Task Identification Strategy

**ID Generation**: Sequential integer assignment
- `next_id` starts at 1, increments after each task addition
- No gaps: Deleting tasks does not reuse IDs
- IDs never change once assigned
- Sequential assignment ensures predictable user experience

**ID Resolution**: Linear search by ID
- Iterate through task list to find matching ID
- Return task if found, raise error if not found
- O(n) lookup acceptable for <1000 tasks

### CLI Control Flow

**Main Menu Loop**:
```
Initialize TaskManager
While True:
  Display menu (7 options)
  Get user input
  If input valid:
    Execute corresponding operation
    If not Exit: return to menu
  Else:
    Display error and re-prompt
```

**User Input Handling**:
- `input()` prompts for user entry
- Strip whitespace from all inputs
- Validate format (numeric for IDs and menu selection)
- Loop with error message until valid input received
- Handle empty input specifically for task descriptions

### Separation of Responsibilities

**models/task.py**: Domain entity
- `Task` dataclass or class with id, description, completed
- No business logic or display logic
- Simple data structure

**services/task_manager.py**: Business logic
- `TaskManager` class with task storage
- Methods: `add_task()`, `get_task()`, `update_task()`, `delete_task()`, `mark_complete()`, `mark_incomplete()`, `list_tasks()`, `task_count()`
- ID generation and validation
- Task existence checks
- No direct user interaction or printing

**cli/menu.py**: Display logic
- `display_menu()` - print formatted menu
- `display_tasks(tasks)` - print task list with aligned columns
- No business logic or state management

**cli/handlers.py**: User interaction
- Handler functions for each menu option
- Call TaskManager methods for operations
- Prompt user, validate input, call business logic
- Display confirmations and errors

**main.py**: Orchestration
- Create TaskManager instance
- Main menu loop
- Coordinate between CLI and service layers

### Error Handling Strategy

**Invalid Input Types**:
- Non-numeric input when expecting ID/menu selection
- Action: Display error message "Please enter a valid number"
- Re-prompt until valid numeric input received

**Invalid Menu Selection**:
- Menu option not in range 1-7
- Action: Display error "Invalid option. Please select 1-7"
- Re-prompt

**Invalid Task ID**:
- ID not found in task list
- Action: Display error "Task with ID X not found"
- Re-prompt for ID
- Operation does not proceed

**Empty Task Description**:
- Empty or whitespace-only description
- Action: Display error "Task description cannot be empty"
- Re-prompt for description
- Task not added or updated

**Empty Task List**:
- View, update, delete, mark operations when no tasks exist
- Action: For view, display "No tasks found" message
- For other operations, display error and re-prompt

**Long Descriptions**:
- Descriptions over 500 characters
- Action: Display error "Description too long (max 500 characters)"
- Re-prompt

**Control Characters/Special Symbols**:
- Acceptable: Allow any printable characters in descriptions
- Sanitize: Strip leading/trailing whitespace, preserve internal formatting
- Display: Print as-is (terminal handles rendering)

### Performance Considerations

**Memory Usage**:
- 1000 tasks @ ~100 bytes each = ~100KB
- Well within 50MB constraint
- No memory leak: In-memory only, cleared on exit

**Response Time**:
- All operations O(n) where n = task count
- For 1000 tasks: <10ms for any operation
- Well within 200ms constraint

**Startup Time**:
- Initialize empty task list: <1ms
- Display menu: <1ms
- Total: <1 second (well under constraint)

## Architecture Decision: Single Python File vs. Modular Structure

**Decision**: Modular structure with clear separation (models/, services/, cli/)

**Rationale**:
- Clean architecture: Separates domain, application, and presentation layers
- Testability: Each module can be tested independently
- Maintainability: Changes to display logic don't affect business logic
- Future evolution: Modular structure enables adding API layer in Phase II without rewriting

**Alternative Considered**: Single file with all code in one script
**Rejected Because**: Violates clean architecture principle, makes testing difficult, harder to evolve to Phase II (web frontend requires separation)

## Implementation Phases

### Phase 0: Research (Completed)

Research findings documented in [research.md](research.md)
- All technical decisions resolved
- No NEEDS CLARIFICATION remaining

### Phase 1: Design

Data model defined in [data-model.md](data-model.md)
- Task entity specification
- Validation rules
- State transitions

Contracts defined in contracts/ directory (N/A for CLI - no external API contracts)

Quickstart guide defined in [quickstart.md](quickstart.md)
- Instructions for running the application
- Example usage walkthrough

### Phase 2: Implementation

To be generated by `/sp.tasks` command
- Testable tasks based on this plan
- Implementation in source structure defined above
- All tasks reference originating tasks for traceability

## Validation Against Requirements

### User Stories Coverage

| User Story | Plan Component | Status |
|------------|----------------|--------|
| Add Task | TaskManager.add_task(), handlers.add_task_handler() | ✅ Covered |
| View Task List | TaskManager.list_tasks(), menu.display_tasks() | ✅ Covered |
| Update Task | TaskManager.update_task(), handlers.update_task_handler() | ✅ Covered |
| Delete Task | TaskManager.delete_task(), handlers.delete_task_handler() | ✅ Covered |
| Mark Complete/Incomplete | TaskManager.mark_complete(), handlers.mark_handler() | ✅ Covered |

### Functional Requirements Coverage

| Requirement | Plan Component | Status |
|-------------|----------------|--------|
| FR-001: Console menu | cli/menu.py.display_menu() | ✅ Covered |
| FR-002: Add tasks | TaskManager.add_task() | ✅ Covered |
| FR-003: Unique sequential IDs | TaskManager.next_id | ✅ Covered |
| FR-004: Display task list | menu.display_tasks() | ✅ Covered |
| FR-005: Update by ID | TaskManager.update_task() | ✅ Covered |
| FR-006: Delete by ID | TaskManager.delete_task() | ✅ Covered |
| FR-007: Mark complete | TaskManager.mark_complete() | ✅ Covered |
| FR-008: Mark incomplete | TaskManager.mark_incomplete() | ✅ Covered |
| FR-009: Validate IDs | TaskManager.get_task() validation | ✅ Covered |
| FR-010: Validate descriptions | Handler input validation | ✅ Covered |
| FR-011: Clear error messages | All handlers with error display | ✅ Covered |
| FR-012: In-memory only | TaskManager uses list | ✅ Covered |
| FR-013: Return to menu | main.py loop structure | ✅ Covered |
| FR-014: Exit option | main.py loop condition | ✅ Covered |

### Success Criteria Alignment

| Success Criterion | Design Decision | Status |
|-----------------|----------------|--------|
| SC-001: Add in <10s | Fast startup, simple operations | ✅ Aligned |
| SC-002: View 50 in <5s | Display efficiency <10ms | ✅ Aligned |
| SC-003: Full workflow <30s | All operations fast | ✅ Aligned |
| SC-004: 100+ tasks no degradation | O(n) operations acceptable | ✅ Aligned |
| SC-005: Clear error messages | Explicit error handling | ✅ Aligned |
| SC-006: Independent features | Modular design | ✅ Aligned |

### Constraints Satisfaction

| Constraint | Design Decision | Status |
|-----------|----------------|--------|
| No databases | In-memory Python list | ✅ Satisfied |
| No files | No file I/O in design | ✅ Satisfied |
| No web frameworks | Pure Python CLI | ✅ Satisfied |
| No external services | Standard library only | ✅ Satisfied |
| No future phase concepts | Only Phase I features | ✅ Satisfied |

## Post-Phase 1 Constitution Check

*Re-evaluated after design completion*

**Result**: All constitution gates still PASSED. No new violations introduced through design decisions.

**Quality Principle Validation**:
- ✅ Clean Architecture: Domain (Task), Application (TaskManager), Presentation (CLI) separated
- ✅ Stateless Services: TaskManager is stateless from external perspective (state is internal)
- ✅ Clear Separation: Each module has single responsibility
- ✅ Cloud-Native Ready: Python executable can be containerized
- ✅ Testability: Modular design enables unit testing

**Ready for Phase 2**: Proceeding to `/sp.tasks` for task generation.
