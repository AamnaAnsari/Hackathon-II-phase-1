from dataclasses import dataclass

@dataclass
class TodoTask:
    """Task ka data structure jo har task ki details store karega."""
    id: int
    title: str
    description: str
    is_completed: bool = False  # Default value False hogi