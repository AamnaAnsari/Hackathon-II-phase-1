# Specification: In-Memory Todo CLI App

## Overview
A simple command-line interface (CLI) application to manage tasks. All data is stored in memory (RAM) during execution.

## Core Data Model
Each task should have:
- `id`: Unique integer
- `title`: String
- `description`: String
- `is_completed`: Boolean (Default: False)

## Required Features
1. **Add Task:** User provides title and description.
2. **View Tasks:** Display all tasks with their ID, Status ([X] for done, [ ] for pending), Title, and Description.
3. **Update Task:** Update title or description by ID.
4. **Delete Task:** Remove a task by ID.
5. **Mark Complete/Incomplete:** Toggle status by ID.

## Technical Constraints
- Language: Python 3.13+
- Tooling: Use `uv` for environment management.
- Logic: No external database; use a Python list or dictionary for storage.
- Structure: Modular code (separate logic from the CLI entry point).