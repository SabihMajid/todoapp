"""
Data models for the Todo CLI application.

This module defines the Task entity with all required attributes.
"""

from typing import Optional
from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id: Unique numeric identifier for the task
        title: Required text description of the task
        description: Optional additional details about the task
        completed: Boolean indicating if the task is completed (True) or pending (False)
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
