"""
Todo CLI Application - Phase 1

A simple command-line interface for managing todo tasks in memory.
"""

import sys
from .services import TaskStore
from .models import Task


class TodoCLI:
    """Command-line interface for the Todo application."""

    def __init__(self):
        """Initialize the CLI with an empty task store."""
        self.store = TaskStore()

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "=" * 50)
        print("TODO CLI APPLICATION")
        print("=" * 50)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete / Incomplete")
        print("0. Exit")
        print("=" * 50)

    def add_task(self):
        """
        Add a new task based on user input.

        Prompts user for title and optional description.
        """
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()

        if not title:
            print("Error: Task title cannot be empty.")
            return

        description = input("Enter task description (optional, press Enter to skip): ").strip()
        description = description if description else None

        task = self.store.add_task(title, description)
        print(f"\nSuccess! Task added:")
        print(f"  ID: {task.id}")
        print(f"  Title: {task.title}")
        if task.description:
            print(f"  Description: {task.description}")
        print(f"  Status: {'Completed' if task.completed else 'Pending'}")

    def run(self):
        """Run the main application loop."""
        while True:
            self.display_menu()
            choice = input("\nSelect an option (0-5): ").strip()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.toggle_task_status()
            elif choice == "0":
                print("\nGoodbye! All task data has been cleared from memory.")
                sys.exit(0)
            else:
                print("\nError: Invalid selection. Please enter a number between 0 and 5.")

            input("\nPress Enter to continue...")

    def view_tasks(self):
        """Display all tasks in the task store."""
        print("\n--- All Tasks ---")
        tasks = self.store.get_all_tasks()

        if not tasks:
            print("No tasks available.")
            return

        print(f"\n{'ID':<5} {'Status':<12} {'Title':<30}")
        print("-" * 50)
        for task in tasks:
            status = "Completed" if task.completed else "Pending"
            print(f"{task.id:<5} {status:<12} {task.title[:30]:<30}")

    def update_task(self):
        """Update an existing task's title and/or description."""
        print("\n--- Update Task ---")
        task_id_input = input("Enter task ID to update: ").strip()

        if not task_id_input or not task_id_input.isdigit():
            print("Error: Please enter a valid numeric task ID.")
            return

        task_id = int(task_id_input)

        new_title = input("Enter new title (leave empty to keep current): ").strip()
        new_description = input("Enter new description (leave empty to keep current): ").strip()
        new_description = new_description if new_description else None

        if not new_title and not new_description:
            print("Error: At least one field (title or description) must be provided.")
            return

        try:
            task = self.store.update_task(task_id, new_title if new_title else None,
                                        new_description)
            print(f"\nSuccess! Task updated:")
            print(f"  ID: {task.id}")
            print(f"  Title: {task.title}")
            if task.description:
                print(f"  Description: {task.description}")
            else:
                print(f"  Description: (none)")
        except ValueError as e:
            print(f"Error: {e}")

    def delete_task(self):
        """Delete a task by its ID."""
        print("\n--- Delete Task ---")
        task_id_input = input("Enter task ID to delete: ").strip()

        if not task_id_input or not task_id_input.isdigit():
            print("Error: Please enter a valid numeric task ID.")
            return

        task_id = int(task_id_input)

        try:
            task = self.store.delete_task(task_id)
            print(f"\nSuccess! Task deleted:")
            print(f"  ID: {task.id}")
            print(f"  Title: {task.title}")
        except ValueError as e:
            print(f"Error: {e}")

    def toggle_task_status(self):
        """Toggle the completion status of a task."""
        print("\n--- Toggle Task Status ---")
        task_id_input = input("Enter task ID: ").strip()

        if not task_id_input or not task_id_input.isdigit():
            print("Error: Please enter a valid numeric task ID.")
            return

        task_id = int(task_id_input)

        try:
            task = self.store.toggle_task_status(task_id)
            new_status = "Completed" if task.completed else "Pending"
            print(f"\nSuccess! Task status toggled:")
            print(f"  ID: {task.id}")
            print(f"  Title: {task.title}")
            print(f"  New Status: {new_status}")
        except ValueError as e:
            print(f"Error: {e}")


def main():
    """Entry point for the Todo CLI application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()
