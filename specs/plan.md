# Implementation Plan - In-Memory Todo App

## Phase 1: Environment Setup
- [ ] Initialize project with `uv init`.
- [ ] Set Python version to 3.13 in `pyproject.toml`.
- [ ] Create folder structure: `src/` for code, `specs/` for documentation.
- [ ] Create `CLAUDE.md` for tool instructions.

## Phase 2: Core Logic Development (src/models.py & src/manager.py)
- [x] Define `TodoTask` Data Class (ID, Title, Description, Status).
- [x] Create `TodoManager` class to handle in-memory storage (List/Dict).
- [x] Implement CRUD Methods:
    - `add_task(title, description)`
    - `get_all_tasks()`
    - `update_task(id, title, description)`
    - `delete_task(id)`
    - `toggle_task_status(id)`

## Phase 3: CLI Interface (src/main.py)
- [x] Create a main loop to accept user input.
- [x] Implement menu options (1. Add, 2. View, 3. Update, 4. Delete, 5. Complete, 6. Exit).
- [x] Connect CLI inputs to `TodoManager` methods.
- [x] Add basic error handling (e.g., "ID not found").

## Phase 4: Verification & Cleanup
- [ ] Test all 5 features manually.
- [ ] Ensure PEP 8 compliance and Type Hinting (as per constitution.md).
- [ ] Finalize README.md with usage instructions.