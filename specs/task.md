# Tasks: Todo In-Memory Python Console App

## Phase 1: Environment Setup
- [x] **Initialize project:** Project structure setup using `uv init`.
- [x] **Python Configuration:** Set Python version to 3.13 in `pyproject.toml`.
- [x] **Directory Structure:** Created `/src` for source code and `/specs` for documentation.
- [x] **AI Instructions:** Created `CLAUDE.md` with operational commands.

## Phase 2: Core Logic Development (src/models.py & src/manager.py)
- [x] **Data Structure:** Defined `TodoTask` Data Class with ID, Title, Description, and Status.
- [x] **Storage Logic:** Created `TodoManager` class for in-memory handling.
- [x] **CRUD Operations:**
    - [x] `add_task`: Logic to create and store tasks.
    - [x] `get_all_tasks`: Logic to retrieve the task list.
    - [x] `update_task`: Logic to modify title/description by ID.
    - [x] `delete_task`: Logic to remove tasks by ID.
    - [x] `toggle_task_status`: Logic to mark tasks as complete/incomplete.
- [x] **Package Setup:** Added `src/__init__.py` for modular imports.

## Phase 3: CLI Interface (src/main.py)
- [x] **App Loop:** Created a continuous `while` loop for user interaction.
- [x] **Menu System:** Implemented options 1 to 6 (Add, View, Update, Delete, Toggle, Exit).
- [x] **Logic Binding:** Connected CLI inputs to `TodoManager` methods.
- [x] **Robustness:** Added basic error handling and `try-except` blocks for ID inputs.

## Phase 4: Verification & Cleanup
- [ ] **Manual Testing:** Perform a full run-through of all 5 features.
- [ ] **Quality Check:** Verify PEP 8 compliance and Type Hinting across all files.
- [ ] **Project Finalization:** Create `README.md` with setup and usage instructions.
- [ ] **Repository Ready:** Final folder cleanup before GitHub push.