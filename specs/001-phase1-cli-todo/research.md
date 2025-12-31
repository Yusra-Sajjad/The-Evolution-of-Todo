# Research: Phase I - Basic Todo CLI

**Feature**: Phase I - Basic Todo CLI
**Date**: 2025-12-29
**Purpose**: Technical decisions and research findings for implementation

## Overview

This document captures technical research findings and decisions for Phase I implementation. All decisions are derived directly from the approved specification and global constitution. No NEEDS CLARIFICATION items remain - all technical questions were resolvable from specification requirements and constitution constraints.

## Decision 1: Python Version

**Decision**: Python 3.11+

**Rationale**:
- Python 3.11 is the most recent stable Python 3 release
- Provides modern type hints and dataclass features
- Constitution specifies Python as backend language
- Version 3.11+ ensures compatibility with modern Python practices

**Alternatives Considered**:
- Python 3.8 (older stable, but missing newer features)
- Python 3.12 (newer, but 3.11 provides sufficient capabilities)

## Decision 2: Data Structure for Task Storage

**Decision**: Python `list` of dataclass objects for Task storage

**Rationale**:
- List maintains insertion order (FR-003: sequential IDs, creation order)
- Dataclass provides clean syntax for Task entity with id, description, completed fields
- Built-in type requires no external dependencies (satisfies no-external-services constraint)
- O(n) lookup is acceptable for scale (<1000 tasks)
- Simple and readable for single-process application

**Alternatives Considered**:
- Dictionary with ID as key: Provides O(1) lookup but doesn't maintain order
- OrderedDict: More complex than needed for Phase I scope
- List of dictionaries: Simpler than dataclass but less type-safe

## Decision 3: Task ID Generation Strategy

**Decision**: Sequential integer assignment with `next_id` counter

**Rationale**:
- FR-003 explicitly requires unique sequential integer IDs starting from 1
- Simple counter increment provides predictable behavior
- No gaps (deleted tasks don't reuse IDs) matches user expectation
- Sequential IDs map directly to list indices in mental model

**Alternatives Considered**:
- Reusing deleted IDs: Would be confusing for users, IDs would change
- UUIDs: Violates FR-003 requirement for sequential integer IDs
- Timestamps: Too large, not sequential, hard to remember

## Decision 4: Module Structure and Separation

**Decision**: Modular structure with models/, services/, cli/ directories

**Rationale**:
- Clean architecture principle (Constitution Principle V)
- Separation of concerns: Domain (Task), Application (TaskManager), Presentation (CLI)
- Testability: Each module can be tested independently
- Maintainability: Changes to one layer don't affect others
- Future evolution: Enables adding API layer in Phase II without rewriting core logic

**Alternatives Considered**:
- Single file with all code: Violates clean architecture, hard to test, hard to evolve
- Two modules (data.py and main.py): Insufficient separation

## Decision 5: Input Validation Strategy

**Decision**: Immediate validation with re-prompt loop

**Rationale**:
- FR-009, FR-010 require validation before operations
- Error messages must be clear (FR-011)
- Loop until valid input ensures data integrity
- Standard CLI pattern for robust applications

**Implementation**:
- Strip whitespace from all inputs
- Validate numeric format for IDs and menu selection (try/except)
- Check non-empty for descriptions
- Validate range for menu selection (1-7)
- Re-prompt with clear error message on validation failure

**Alternatives Considered**:
- Accept any input and handle errors later: Violates specification requirements
- Exit on invalid input: Poor user experience
- Use external validation library: Adds dependency (violates no-external-services)

## Decision 6: Task Description Length Limit

**Decision**: 500 character maximum

**Rationale**:
- Specification mentions "reasonable maximum length (e.g., 500 characters)" in data model constraints
- 500 characters provides sufficient space for detailed tasks
- Short enough to display in CLI without wrapping issues
- Easy to implement and validate

**Alternatives Considered**:
- No limit: Could cause display issues, unclear upper bound
- 100 characters: Too restrictive for detailed tasks
- 1000 characters: Too long for comfortable CLI display

## Decision 7: Task Completion Status Representation

**Decision**: Boolean (True/False) where True = Complete

**Rationale**:
- Simple and unambiguous
- Python boolean type is clear and idiomatic
- Easy to display as "Complete"/"Incomplete" strings in CLI
- Matches specification enum requirement (two values)

**Alternatives Considered**:
- Integer (0/1): Less readable than boolean
- String ("complete"/"incomplete"): More error-prone (typos)
- Enum: Overkill for two states, adds complexity

## Decision 8: Error Message Format

**Decision**: User-friendly, actionable messages

**Rationale**:
- FR-011 requires clear error messages
- SC-005 requires 100% clarity on first attempt
- Messages should explain what went wrong and how to fix

**Examples**:
- "Invalid option. Please select 1-7"
- "Task with ID 5 not found"
- "Task description cannot be empty"
- "Description too long (max 500 characters)"
- "Please enter a valid number"

**Alternatives Considered**:
- Technical error codes: Not user-friendly
- Generic "Error" messages: Not actionable
- Stack traces: Too technical, violate user-focused design

## Decision 9: Task List Display Format

**Decision**: Aligned columnar format with visual distinction for completed tasks

**Rationale**:
- FR-004 requires displaying ID, description, completion status
- SC-002 requires viewing 50 tasks in under 5 seconds (needs readability)
- Aligned columns enable quick scanning
- Visual distinction (e.g., [x] vs [ ]) clearly shows status

**Example Format**:
```
ID  Description                    Status
--- ----------------------------- ------------
 1  Buy groceries                   [ ]
 2  Complete project proposal        [x]
 3  Call client about meeting        [ ]
```

**Alternatives Considered**:
- Single line per task: Harder to scan, no alignment
- Full verbose output: Too verbose for quick scanning
- Color coding: Not specified, basic text only (per spec constraints)

## Decision 10: No Dependencies (Python Standard Library Only)

**Decision**: Use only Python standard library

**Rationale**:
- Constitution Phase I constraints: No web frameworks, no external services
- Simplicity: Reduces deployment complexity
- Portability: Runs on any system with Python installed
- No dependency management needed
- Satisfies requirement for in-memory storage only (no databases)

**Alternatives Considered**:
- Click/Typer for CLI: External dependency, overkill for Phase I
- Pydantic for validation: External dependency, can validate manually
- Rich/Colorama for display: External dependency, basic text sufficient

## Decision 11: Application Entry Point

**Decision**: `src/main.py` with `if __name__ == "__main__":` guard

**Rationale**:
- Standard Python pattern for executable modules
- Enables importing modules without executing
- Single entry point simplifies launching
- Can be executed directly: `python src/main.py`

**Alternatives Considered**:
- `__main__.py`: Would make directory a package, not needed for Phase I
- Entry point script: Additional complexity, not needed for single-process app

## Decision 12: Performance Optimization Strategy

**Decision**: No premature optimization; simple O(n) operations

**Rationale**:
- SC-004: System handles 100+ tasks without degradation - O(n) is sufficient
- SC-001-003: Sub-second performance requirements - O(n) provides <10ms for 1000 tasks
- YAGNI principle (You Aren't Gonna Need It)
- Constitution: No premature optimization
- Simple linear search is easy to understand and maintain

**Performance Analysis**:
- 1000 tasks @ ~10ms per operation = well under 200ms constraint
- Memory: ~100KB for 1000 tasks = well under 50MB constraint
- Startup: <1ms for initialization, <1s total = meets constraint

**Alternatives Considered**:
- Index-based lookup (dict mapping ID to task): More complex, not needed for <1000 tasks
- Caching: Unnecessary for in-memory operations

## Summary

All technical decisions derived from:
- Approved specification (spec.md)
- Global constitution (constitution.md)
- Best practices for Python CLI applications

No NEEDS CLARIFICATION items remain. All research complete and ready for implementation.

## Constitution Compliance Verification

✅ No databases - In-memory Python list used
✅ No files - No file I/O operations
✅ No web frameworks - Pure Python CLI
✅ No external services - Standard library only
✅ No future phase concepts - Only Phase I features implemented
✅ Clean architecture - Domain, Application, Presentation separated
✅ Clear separation of concerns - Each module has single responsibility

All decisions conform to constitution requirements.
