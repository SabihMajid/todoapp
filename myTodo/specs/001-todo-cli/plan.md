# Implementation Plan: Phase 1 Todo CLI Application

**Branch**: `001-todo-cli` | **Date**: 2026-01-02 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-todo-cli/spec.md`

## Summary

Implement a simple in-memory Python CLI application for managing todo tasks. The application provides menu-driven interface for adding, viewing, updating, deleting, and toggling task completion status. All data is stored in memory only and resets on application exit.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory (no database, no files)
**Testing**: Manual testing (no automated tests in Phase 1)
**Target Platform**: Console/Terminal (stdin/stdout)
**Project Type**: Single Python project with CLI interface
**Performance Goals**: All operations complete within 1 second
**Constraints**:
- No external libraries allowed
- No persistence mechanisms (file I/O, databases)
- No web interface or authentication
- Simple, beginner-friendly code
**Scale/Scope**: Single-user, single-session application

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Compliance Status: ✅ PASS

- **I. Spec-First Development**: ✅ Implemented via spec.md → plan.md → tasks.md workflow
- **II. Agentic Workflow Adherence**: ✅ Following Spec → Plan → Tasks → Implementation sequence
- **III. In-Memory Storage Only**: ✅ No file I/O, databases, or serialization
- **IV. Clean Code & Simplicity**: ✅ Using standard library, dataclasses, simple functions
- **V. Deterministic CLI Behavior**: ✅ Sequential IDs, consistent formatting, clear messages

## Project Structure

### Documentation (this feature)

```text
specs/001-todo-cli/
├── plan.md              # This file (technical architecture)
├── spec.md              # User requirements and acceptance criteria
├── tasks.md             # Implementation task breakdown
├── checklists/
│   └── requirements.md   # Specification quality validation
└── history/prompts/     # Prompt history records
```

### Source Code (repository root)

```text
myTodo/
├── src/
│   └── todo_cli/        # Package namespace
│       ├── __init__.py   # Package initialization
│       ├── main.py       # CLI interface and menu logic
│       ├── models.py     # Task data model
│       └── services.py   # Task management business logic
├── .venv/               # Virtual environment (managed by UV)
├── .gitignore           # Git ignore patterns
├── pyproject.toml        # Project configuration
└── README.md             # Setup and usage documentation
```

**Structure Decision**: Using Python package structure (`src/todo_cli/`) to follow Python packaging best practices and enable UV integration. The separation of models, services, and CLI follows clean architecture principles.

## Complexity Tracking

No constitution violations - all design decisions align with Phase 1 constraints and requirements.

## Data Model Design

### Task Entity

**Purpose**: Represents a single todo item with all required attributes.

**Fields**:
- `id`: int (unique, sequential, auto-generated)
- `title`: str (required, non-empty)
- `description`: Optional[str] (optional details)
- `completed`: bool (default: False)

**Validation**:
- Title must be non-empty string (after stripping whitespace)
- Description is optional, but if provided, stripped of whitespace

**State Transitions**:
- Created with `completed = False`
- Toggles between False (Pending) and True (Completed)

### TaskStore Entity

**Purpose**: In-memory collection manager for Task entities.

**Attributes**:
- `_tasks`: List[Task] (internal storage)
- `_next_id`: int (counter for sequential ID generation)

**Operations**:
- `add_task(title, description) -> Task`: Create and store new task
- `get_all_tasks() -> List[Task]`: Retrieve copy of all tasks
- `update_task(task_id, title, description) -> Task`: Modify existing task
- `delete_task(task_id) -> Task`: Remove task from storage
- `toggle_task_status(task_id) -> Task`: Toggle completed status

**Constraints**:
- All operations perform ID validation
- Throws ValueError for invalid IDs or empty titles
- Returns copy of task list to prevent external modification

## CLI Interface Design

### Menu Options

```
0. Exit
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete / Incomplete
```

### Input/Output Format

**Add Task**:
```
--- Add New Task ---
Enter task title: [user input]
Enter task description (optional, press Enter to skip): [user input]

Success! Task added:
  ID: 1
  Title: [task title]
  Description: [description if provided]
  Status: Pending
```

**View Tasks**:
```
--- All Tasks ---
ID    Status       Title
------------------------------------
1      Pending      [title]
2      Completed    [title]
```

**Empty List**:
```
--- All Tasks ---
No tasks available.
```

**Error Messages**:
- "Task title cannot be empty."
- "Task ID X does not exist."
- "Error: Please enter a valid numeric task ID."
- "At least one of title or description must be provided."

### Error Handling Strategy

1. **Menu Selection**: Validate input is digit 0-5, otherwise display error and retry
2. **Task ID Input**: Validate numeric, then check task existence, throw ValueError if invalid
3. **Title Validation**: Reject empty strings (after strip()), throw ValueError
4. **Description**: Optional field, if provided, strip whitespace
5. **Partial Updates**: Allow updating title only, description only, or both

## Implementation Dependencies

### Sequential Dependencies

1. **Setup Phase** (T001-T003): No dependencies
2. **Foundational Phase** (T004-T006): Depends on Setup
3. **User Story Phases** (T007-T036): All depend on Foundational
   - Service methods must exist before CLI can call them
   - Service layer methods before CLI implementation
4. **Polish Phase** (T037-T044): Depends on all user story completion

### File Dependencies

- `models.py` → Must exist before `services.py` imports Task
- `services.py` → Must exist before `main.py` imports TaskStore
- `main.py` → Depends on both models and services

### Parallel Opportunities

None - simple project structure with clear sequential dependencies. All tasks are sequential due to single-file dependencies and shared state.

## Technology Decisions

### Python Version: 3.13+

**Rationale**: Latest stable Python release with modern type hints, dataclass improvements, and performance enhancements.

### Package Manager: UV

**Rationale**: Fast, modern Python package manager with excellent dependency resolution and virtual environment management. Better performance than pip/venv.

**Alternatives Considered**:
- pip + venv: Slower, more manual setup
- poetry: More complex for simple project

### No External Libraries

**Rationale**: Phase 1 is intentionally simple. Standard library provides all needed functionality:
- `dataclasses`: Clean data model
- `typing`: Type hints for clarity
- `sys`: Clean application exit
- No need for argparse or click - simple menu loop sufficient

### In-Memory Storage

**Rationale**: Teaches basic data structure management without persistence complexity. Aligns with Phase 1 scope.

**Alternatives Considered**:
- File-based (JSON, pickle): Out of scope for Phase 1
- Database: Too complex for learning project

## Operational Readiness

### Testing Approach

**Manual Testing**: Phase 1 relies on manual CLI testing rather than automated tests.

**Test Scenarios**:
1. Add task with title and description
2. Add task with title only
3. Attempt to add task with empty title
4. View tasks with multiple items
5. View tasks with empty list
6. Toggle task status (pending → complete → pending)
7. Update task (title only, description only, both)
8. Delete task and verify removal
9. Attempt operations on invalid task IDs
10. Test all menu options

### Deployment Strategy

No deployment needed - standalone console application. Users run via:
```bash
cd myTodo
uv run python -m todo_cli.main
```

### Observability

**Console Output**: All operations provide clear user feedback
- Success messages confirm task creation/modification
- Error messages explain what went wrong
- Menu prompts guide user through interactions

### Runbook: Testing Checklist

- [ ] Launch application successfully
- [ ] Add task with title and description
- [ ] Add task with title only
- [ ] View all tasks
- [ ] Toggle task to completed
- [ ] View tasks showing status change
- [ ] Update task title
- [ ] Delete task and verify removal
- [ ] Attempt invalid task ID (expect error)
- [ ] Attempt empty task title (expect error)
- [ ] Exit application cleanly

## Risk Analysis and Mitigation

### Risk 1: Data Loss on Exit

**Blast Radius**: User loses all tasks when application closes
**Probability**: 100% (intentional design)
**Mitigation**: Clear messaging in exit message: "All task data has been cleared from memory"

### Risk 2: User Input Errors

**Blast Radius**: Application crashes on invalid input
**Probability**: Low (proper validation)
**Mitigation**:
- Try-catch around numeric conversions
- ValueError handling for invalid operations
- Clear error messages guide user

### Risk 3: ID Confusion After Deletion

**Blast Radius**: User confused by non-consecutive IDs after deletion
**Probability**: Medium
**Mitigation**: Documentation in README explaining IDs are sequential but may have gaps after deletion

## Evaluation and Validation

### Definition of Done

- [ ] All 44 tasks from tasks.md marked complete
- [ ] All 5 user stories tested manually
- [ ] Application runs without errors
- [ ] All error paths tested
- [ ] README.md provides clear setup instructions
- [ ] Constitution compliance verified
- [ ] UV sync succeeds
- [ ] Package structure follows Python best practices

### Output Validation

**Requirements Coverage**:
- FR-001 to FR-012: All functional requirements implemented
- User Stories 1-5: All acceptance scenarios met
- Success Criteria: All measurable outcomes achieved (timing, functionality)

**Quality Checks**:
- Code is readable and beginner-friendly
- Functions have docstrings
- Error messages are clear and actionable
- Menu interface is consistent
- No external dependencies used

### Architecture Decision Records

No significant architectural decisions requiring ADRs - all design choices are straightforward and align with Phase 1 constraints.

---

**Version**: 1.0.0 | **Created**: 2026-01-02 | **Status**: Complete
