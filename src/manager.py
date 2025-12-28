from typing import List, Optional
from src.models import TodoTask

class TodoManager:
    """In-memory storage aur CRUD operations ko manage karne ki class."""
    
    def __init__(self) -> None:
        self.tasks: List[TodoTask] = []
        self._next_id: int = 1  # Automatic ID generation ke liye

    def add_task(self, title: str, description: str) -> TodoTask:
        """Naya task add karne ka method."""
        new_task = TodoTask(
            id=self._next_id,
            title=title,
            description=description
        )
        self.tasks.append(new_task)
        self._next_id += 1
        return new_task

    def get_all_tasks(self) -> List[TodoTask]:
        """Tamam tasks ki list return karta hai."""
        return self.tasks

    def get_task_by_id(self, task_id: int) -> Optional[TodoTask]:
        """ID ki madad se specific task dhoondta hai."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """Task ki details update karta hai."""
        task = self.get_task_by_id(task_id)
        if task:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """Task ko list se remove karta hai."""
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def toggle_task_status(self, task_id: int) -> bool:
        """Task ko complete ya incomplete mark karta hai."""
        task = self.get_task_by_id(task_id)
        if task:
            task.is_completed = not task.is_completed
            return True
        return False