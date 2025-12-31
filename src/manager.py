from typing import List, Optional
from src.models import TodoTask

class TodoManager:
    """In-memory storage aur CRUD operations ko manage karne ki class."""
    
    def __init__(self) -> None:
        self.tasks: List[TodoTask] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str) -> TodoTask:
        new_task = TodoTask(
            id=self._next_id,
            title=title,
            description=description
        )
        self.tasks.append(new_task)
        self._next_id += 1
        return new_task

    def get_all_tasks(self) -> List[TodoTask]:
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Optional[TodoTask]:
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        task = self.get_task_by_id(task_id)
        if task:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def toggle_task_status(self, task_id: int) -> bool:
        task = self.get_task_by_id(task_id)
        if task:
            task.is_completed = not task.is_completed
            return True
        return False

    # --- Fixed Indentation Yahan Hai ---
    def mark_as_completed(self, task_id: int) -> bool:
        """Task ko specifically complete mark karne ke liye."""
        task = self.get_task_by_id(task_id)
        if task:
            task.is_completed = True
            return True
        return False

    def mark_as_incomplete(self, task_id: int) -> bool:
        """Task ko specifically incomplete mark karne ke liye."""
        task = self.get_task_by_id(task_id)
        if task:
            task.is_completed = False
            return True
        return False