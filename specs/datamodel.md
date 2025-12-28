# Data Model: Todo In-Memory Python Console App

## 1. Entities

### `TodoTask` (Data Class)
The fundamental unit of the application.
- `id` (int): A unique identifier assigned to each task.
- `title` (str): The heading or name of the task.
- `description` (str): Detailed information about the task.
- `is_completed` (bool): Status flag (Defaults to `False`).

### `TodoManager` (Service Class)
The controller responsible for managing data operations.
- `tasks` (List[TodoTask]): A collection of tasks stored in RAM.
- `_next_id` (int): A counter used to assign the next available unique ID.

## 2. Logic Flow (CRUD Operations)
- **Create**: `add_task()` -> Instantiates a new `TodoTask` and appends it to the list.
- **Read**: `get_all_tasks()` -> Returns the complete list of tasks.
- **Update**: `update_task()` -> Matches the task by ID and modifies its attributes.
- **Delete**: `delete_task()` -> Permanently removes the task object from the list.
- **Toggle**: `toggle_task_status()` -> Flips the boolean value of `is_completed`.