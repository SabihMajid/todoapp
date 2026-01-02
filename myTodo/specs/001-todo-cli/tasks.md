---

description: "Task list for Phase 1 Todo CLI App implementation"
---

# Tasks: Phase 1 Todo In-Memory Console App

**Input**: Feature specification from `/specs/001-todo-cli/spec.md`
**Prerequisites**: spec.md (required), plan.md (empty - using spec directly)

**Tests**: No tests specified in requirements - tasks focus on implementation only

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/` at repository root
- **Simple CLI structure**: `src/main.py`, `src/models.py`, `src/services.py`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create Python project structure with src/ directory
- [X] T002 Initialize project with UV and set Python 3.13+ compatibility
- [X] T003 Create pyproject.toml for project metadata with UV

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Task data model in src/models.py with fields: id (int), title (str), description (Optional[str]), completed (bool)
- [X] T005 Create TaskStore class in src/services.py with in-memory list storage
- [X] T006 Implement unique ID generation logic in TaskStore class (sequential starting from 1)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can create new tasks with title and optional description

**Independent Test**: Launch application, create multiple tasks with various titles and descriptions, confirm each task appears with unique ID and "Pending" status

### Implementation for User Story 1

- [X] T007 [US1] Implement add_task method in TaskStore class in src/services.py
- [X] T008 [US1] Add title validation in add_task method (reject empty titles)
- [X] T009 [US1] Set default status to "Pending" in Task model in src/models.py
- [X] T010 [US1] Implement CLI "Add Task" menu option in src/main.py
- [X] T011 [US1] Add user input handling for title and description in src/main.py
- [X] T012 [US1] Display success message after task creation in src/main.py
- [X] T013 [US1] Handle empty title input with error message in src/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional - users can add tasks

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can see a list of all tasks with ID, title, and status

**Independent Test**: Add multiple tasks (some completed, some pending), select "View Tasks", confirm all tasks display with clear formatting

### Implementation for User Story 2

- [X] T014 [US2] Implement get_all_tasks method in TaskStore class in src/services.py
- [X] T015 [US2] Implement CLI "View Tasks" menu option in src/main.py
- [X] T016 [US2] Format task display showing ID, Title, and Status in src/main.py
- [X] T017 [US2] Display "No tasks available" message for empty task list in src/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P1) 🎯 MVP

**Goal**: Users can toggle task completion status between Pending and Completed

**Independent Test**: Create a task, mark as complete, view to confirm, mark back to pending, verify change

### Implementation for User Story 3

- [X] T018 [US3] Implement toggle_task_status method in TaskStore class in src/services.py
- [X] T019 [US3] Add validation for invalid task IDs in toggle_task_status method in src/services.py
- [X] T020 [US3] Implement CLI "Mark Complete/Incomplete" menu option in src/main.py
- [X] T021 [US3] Add user input handling for task ID in src/main.py
- [X] T022 [US3] Display error message for invalid task IDs in src/main.py
- [X] T023 [US3] Display success message after status toggle in src/main.py

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all be independently functional (MVP complete!)

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P2)

**Goal**: Users can permanently remove tasks by ID

**Independent Test**: Create multiple tasks, delete a specific task by ID, view list to confirm task removed and others remain

### Implementation for User Story 4

- [X] T024 [US4] Implement delete_task method in TaskStore class in src/services.py
- [X] T025 [US4] Add validation for invalid task IDs in delete_task method in src/services.py
- [X] T026 [US4] Implement CLI "Delete Task" menu option in src/main.py
- [X] T027 [US4] Add user input handling for task ID in src/main.py
- [X] T028 [US4] Display error message for invalid task IDs in src/main.py
- [X] T029 [US4] Display confirmation message after successful deletion in src/main.py

**Checkpoint**: At this point, User Story 4 should be independently functional

---

## Phase 7: User Story 5 - Update Task Information (Priority: P2)

**Goal**: Users can modify title and/or description of existing tasks

**Independent Test**: Create a task, update title and/or description, view task to confirm changes reflected

### Implementation for User Story 5

- [X] T030 [US5] Implement update_task method in TaskStore class in src/services.py
- [X] T031 [US5] Add validation for invalid task IDs in update_task method in src/services.py
- [X] T032 [US5] Implement CLI "Update Task" menu option in src/main.py
- [X] T033 [US5] Add user input handling for task ID, new title, and new description in src/main.py
- [X] T034 [US5] Display error message for invalid task IDs in src/main.py
- [X] T035 [US5] Handle partial updates (title only or description only) in src/main.py
- [X] T036 [US5] Display success message after task update in src/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T037 Build main CLI menu loop in src/main.py with all menu options
- [X] T038 Implement menu selection validation in src/main.py
- [X] T039 Add "Exit" option to terminate application in src/main.py
- [X] T040 Format consistent column widths for task display in src/main.py
- [X] T041 Ensure all error messages are clear and actionable in src/main.py
- [X] T042 Add user-friendly prompts for all menu options in src/main.py
- [X] T043 Test edge cases: non-numeric task IDs, empty inputs, special characters in src/main.py
- [X] T044 Verify all operations complete within 1 second performance target

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can proceed in priority order: P1 (US1, US2, US3) → P2 (US4, US5)
  - Each story is independently testable after completion
- **Polish (Phase 8)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - Independent but builds on US1 for testing
- **User Story 3 (P1)**: Can start after Foundational (Phase 2) - Works with US1 and US2
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - Independent test capability
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - Independent test capability

### Within Each User Story

- Service layer methods before CLI implementation
- Core implementation before error handling
- Story complete before moving to next priority

### Parallel Opportunities

Within Phase 2 (Foundational):
- Task model creation (T004) and TaskStore class (T005) can proceed in sequence
- ID generation (T006) must wait for TaskStore class

Within User Story 1:
- Service methods (T007, T008, T009) can proceed sequentially
- CLI implementation tasks (T010-T013) must wait for service methods

No true parallel execution opportunities due to simple project structure and sequential dependencies.

---

## Implementation Strategy

### MVP First (User Stories 1, 2, 3 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 - Add Tasks
4. Complete Phase 4: User Story 2 - View Tasks
5. Complete Phase 5: User Story 3 - Mark Complete/Incomplete
6. **STOP and VALIDATE**: Test all three stories independently
7. Deploy/demo if ready - Core MVP is functional!

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Add task creation works
3. Add User Story 2 → Test independently → View tasks works
4. Add User Story 3 → Test independently → Toggle status works → MVP complete!
5. Add User Story 4 → Test independently → Delete tasks works
6. Add User Story 5 → Test independently → Update tasks works
7. Add Polish → Finalize menu and formatting
8. Each story adds value without breaking previous stories

---

## Notes

- All tasks are sequential due to simple project structure and single-file dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Stop at any checkpoint to validate story independently
- No external libraries permitted - standard library only
- All data is in-memory only (no persistence)
- All operations must complete within 1 second
