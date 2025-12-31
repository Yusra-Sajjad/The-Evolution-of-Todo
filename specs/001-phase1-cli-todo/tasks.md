---

description: "Task list for Phase I - Basic Todo CLI implementation"
---

# Tasks: Phase I - Basic Todo CLI

**Input**: Design documents from `/specs/001-phase1-cli-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Not included - tests not specified in Phase I requirements

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths follow plan.md structure: src/models/, src/services/, src/cli/, src/main.py

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create src/ directory structure with models/, services/, cli/ subdirectories per plan.md
- [X] T002 Create src/__init__.py, src/models/__init__.py, src/services/__init__.py, src/cli/__init__.py for Python package structure

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T003 Create Task dataclass model in src/models/task.py with id, description, completed fields
- [X] T004 Implement TaskManager class in src/services/task_manager.py with in-memory task storage (List[Task], next_id counter)
- [X] T005 Implement TaskManager.add_task() method to create tasks with sequential IDs and validate description non-empty
- [X] T006 Implement TaskManager.get_task(task_id: int) -> Task method to find task by ID or raise error if not found
- [X] T007 Implement TaskManager.list_tasks() -> List[Task] method to return all tasks
- [X] T008 Implement TaskManager.update_task(task_id: int, new_description: str) method to update task description
- [X] T009 Implement TaskManager.delete_task(task_id: int) method to remove task from list
- [X] T010 Implement TaskManager.mark_complete(task_id: int) method to set task.completed = True
- [X] T011 Implement TaskManager.mark_incomplete(task_id: int) method to set task.completed = False
- [X] T012 Implement display_menu() function in src/cli/menu.py to print 7-option numbered menu
- [X] T013 Implement display_tasks(tasks: List[Task]) function in src/cli/menu.py to print formatted table with ID, description, status columns
- [X] T014 Implement input validation helper get_numeric_input(prompt: str) -> int in src/cli/handlers.py with re-prompt on invalid input
- [X] T015 Implement input validation helper get_non_empty_input(prompt: str) -> str in src/cli/handlers.py with re-prompt on empty/whitespace input

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list

**Independent Test**: Launch application, select Add Task, enter valid description, verify task appears with unique ID

### Implementation for User Story 1

- [X] T016 [US1] Implement add_task_handler(task_manager: TaskManager) in src/cli/handlers.py (depends on T004, T005, T014, T015)
- [X] T017 [US1] Add menu option 1 in main application loop to call add_task_handler() in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Enable users to view all tasks in a list format with ID, description, and status

**Independent Test**: Add several tasks, select View Task List, verify all tasks displayed with correct information

### Implementation for User Story 2

- [X] T018 [US2] Implement view_tasks_handler(task_manager: TaskManager) in src/cli/handlers.py (depends on T007, T013)
- [X] T019 [US2] Add menu option 2 in main application loop to call view_tasks_handler() in src/main.py
- [X] T020 [US2] Handle empty task list case in view_tasks_handler() to display "No tasks found" message

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task (Priority: P1)

**Goal**: Enable users to update task descriptions by referencing task ID

**Independent Test**: Add a task, select Update Task, enter valid ID and new description, verify task description updated

### Implementation for User Story 3

- [X] T021 [US3] Implement update_task_handler(task_manager: TaskManager) in src/cli/handlers.py (depends on T006, T008, T014, T015)
- [X] T022 [US3] Add menu option 3 in main application loop to call update_task_handler() in src/main.py

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Task (Priority: P1)

**Goal**: Enable users to remove tasks from their todo list by referencing task ID

**Independent Test**: Add a task, select Delete Task, enter its ID, verify task no longer appears in task list

### Implementation for User Story 4

- [X] T023 [US4] Implement delete_task_handler(task_manager: TaskManager) in src/cli/handlers.py (depends on T006, T009, T014)
- [X] T024 [US4] Add menu option 4 in main application loop to call delete_task_handler() in src/main.py

**Checkpoint**: At this point, User Stories 1, 2, 3, AND 4 should all work independently

---

## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P1)

**Goal**: Enable users to toggle task completion status between complete and incomplete

**Independent Test**: Add a task, mark it as complete, verify status changed, then mark it as incomplete, verify it toggles back

### Implementation for User Story 5

- [X] T025 [US5] Implement mark_complete_handler(task_manager: TaskManager) in src/cli/handlers.py (depends on T006, T010, T014)
- [X] T026 [US5] Implement mark_incomplete_handler(task_manager: TaskManager) in src/cli/handlers.py (depends on T006, T011, T014)
- [X] T027 [US5] Add menu options 5 and 6 in main application loop to call mark handlers in src/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Application Boot and Exit Flow (Priority: P1)

**Goal**: Implement application startup, main menu loop, and graceful exit

**Independent Test**: Launch application, verify menu displays, verify exit option terminates application

### Implementation for Application Boot and Exit

- [X] T028 Create main() function in src/main.py that initializes TaskManager and enters main menu loop
- [X] T029 Implement main menu while loop in src/main.py that displays menu, gets input, executes handlers, repeats until Exit selected
- [X] T030 Add menu option 7 (Exit) handler in src/main.py to terminate application loop
- [X] T031 Add if __name__ == "__main__": guard to main() function in src/main.py for direct execution
- [X] T032 Add "Goodbye!" message on application exit in src/main.py

**Checkpoint**: Complete application ready for testing

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phases 3-7)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1, P1, P1, P1, P1 - all same priority)
- **Application Boot (Phase 8)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (Add Task)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (View Task List)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (Update Task)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (Delete Task)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable
- **User Story 5 (Mark Complete/Incomplete)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable

### Within Each Phase

**Foundational (Phase 2) Dependencies**:
- T003 (Task model) before all TaskManager methods (T004-T011)
- T004 (TaskManager class) before all TaskManager methods
- T004 before all handler functions (they depend on TaskManager)
- T005-T011: TaskManager methods can be implemented in any order
- T012-T015: Menu display and validation helpers can be implemented in any order after T003

**User Story Implementation Dependencies**:
- Foundational tasks must complete before any user story work
- Within each user story: handler function before menu option integration
- Main menu loop integration (T029) requires all handlers to be implemented first

### Parallel Opportunities

- **Setup (Phase 1)**: T001 and T002 can run in parallel
- **Foundational (Phase 2)**:
  - TaskManager methods (T005-T011) can be implemented in parallel after T004
  - Menu helpers (T012-T015) can be implemented in parallel
- **User Stories (Phases 3-7)**: Once Foundational phase completes, all user stories can be worked on in parallel (if team capacity allows)
- **Handler Functions**: All user story handlers (T016, T018, T021, T023, T025, T026) can be implemented in parallel after Foundational
- **Main Menu Integration**: All menu option additions (T017, T019, T022, T024, T027) can be done together in T029

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Task)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Demo if ready (can add tasks, but cannot yet view them)

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 (Add Task) → Test independently
3. Add User Story 2 (View Task List) → Test independently → Now have working add+view (MVP!)
4. Add User Story 3 (Update Task) → Test independently
5. Add User Story 4 (Delete Task) → Test independently
6. Add User Story 5 (Mark Complete/Incomplete) → Test independently
7. Complete Phase 8 (Application Boot/Exit) → Full application complete
8. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Add Task)
   - Developer B: User Story 2 (View Task List)
   - Developer C: User Story 3 (Update Task)
   - Developer D: User Story 4 (Delete Task)
   - Developer E: User Story 5 (Mark Complete/Incomplete)
3. Stories complete and integrate independently
4. One developer completes Phase 8 (Application Boot/Exit)

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Tests are NOT included (not specified in Phase I requirements)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- All tasks reference originating design documents: spec.md, plan.md, data-model.md, research.md

---

## Task References

Each task is traceable to:
- **Specification**: spec.md - user stories and functional requirements
- **Plan**: plan.md - architecture and technical decisions
- **Data Model**: data-model.md - Task entity definition
- **Research**: research.md - technical justifications

Example traceability:
- T016 (add_task_handler) → US1 (Add Task) → FR-002 (add tasks) → FR-003 (unique IDs) → FR-010 (validate descriptions) → research.md Decision 5 (validation strategy)
- T018 (view_tasks_handler) → US2 (View Task List) → FR-004 (display task list) → plan.md Section "Task List Display Format"
