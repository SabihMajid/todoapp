"""
Task management services for Todo CLI application.

This module provides the TaskStore class for managing tasks in memory.
"""

from typing import List, Optional
from .models import Task


class TaskStore:
    """
    Manages a collection of tasks in memory.

    Provides methods for creating, retrieving, updating, and deleting tasks.
    Tasks are stored in a Python list and are not persisted between sessions.
    """

    def __init__(self):
        """Initialize an empty task store."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Create and store a new task.

        Args:
            title: Required title for the task (must be non-empty)
            description: Optional description for the task

        Returns:
            Task: The newly created task with assigned ID

        Raises:
            ValueError: If title is empty or None
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip() if description else None,
            completed=False
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks in the store.

        Returns:
            List[Task]: List of all tasks, may be empty
        """
        return self._tasks.copy()

    def update_task(self, task_id: int, title: Optional[str] = None,
                  description: Optional[str] = None) -> Task:
        """
        Update an existing task's title and/or description.

        Args:
            task_id: ID of the task to update
            title: New title (optional, updates if provided)
            description: New description (optional, updates if provided)

        Returns:
            Task: The updated task

        Raises:
            ValueError: If task_id does not exist or both title and description are None
        """
        task = self._find_task(task_id)
        if task is None:
            raise ValueError(f"Task ID {task_id} does not exist")

        if title is None and description is None:
            raise ValueError("At least one of title or description must be provided")

        if title is not None:
            task.title = title.strip()
        if description is not None:
            task.description = description.strip() if description.strip() else None

        return task

    def delete_task(self, task_id: int) -> Task:
        """
        Delete a task by its ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            Task: The deleted task

        Raises:
            ValueError: If task_id does not exist
        """
        task = self._find_task(task_id)
        if task is None:
            raise ValueError(f"Task ID {task_id} does not exist")

        self._tasks.remove(task)
        return task

    def toggle_task_status(self, task_id: int) -> Task:
        """
        Toggle the completion status of a task.

        Args:
            task_id: ID of the task to toggle

        Returns:
            Task: The task with toggled status

        Raises:
            ValueError: If task_id does not exist
        """
        task = self._find_task(task_id)
        if task is None:
            raise ValueError(f"Task ID {task_id} does not exist")

        task.completed = not task.completed
        return task

    def _find_task(self, task_id: int) -> Optional[Task]:
        """
        Find a task by its ID.

        Args:
            task_id: ID of the task to find

        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None
