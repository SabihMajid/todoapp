"""
Simple demo script to test Todo CLI functionality without manual input.
This simulates the application flow automatically.
"""

from src.todo_cli.main import TodoCLI


def demo_add_and_view():
    """Demonstrate adding tasks and viewing them."""
    print("=== TODO CLI DEMO ===\n")

    cli = TodoCLI()

    # Add first task
    print("[Demo] Adding task 1: Buy Groceries")
    task1 = cli.store.add_task("Buy Groceries", "Milk, Bread, Eggs")
    print(f"  Created: ID={task1.id}, Title={task1.title}, Status={'Completed' if task1.completed else 'Pending'}\n")

    # Add second task
    print("[Demo] Adding task 2: Write Report")
    task2 = cli.store.add_task("Write Report", "Due Friday")
    print(f"  Created: ID={task2.id}, Title={task2.title}, Status={'Completed' if task2.completed else 'Pending'}\n")

    # View all tasks
    print("[Demo] Viewing all tasks:")
    tasks = cli.store.get_all_tasks()
    print(f"\n{'ID':<5} {'Status':<12} {'Title':<30}")
    print("-" * 50)
    for task in tasks:
        status = "Completed" if task.completed else "Pending"
        print(f"{task.id:<5} {status:<12} {task.title[:30]:<30}")
    print()

    # Toggle task status
    print("[Demo] Marking task 1 as completed")
    cli.store.toggle_task_status(1)
    task1 = cli.store._find_task(1)
    print(f"  Updated: ID={task1.id}, Status={'Completed' if task1.completed else 'Pending'}\n")

    # View tasks again
    print("[Demo] Viewing all tasks after status change:")
    tasks = cli.store.get_all_tasks()
    print(f"\n{'ID':<5} {'Status':<12} {'Title':<30}")
    print("-" * 50)
    for task in tasks:
        status = "Completed" if task.completed else "Pending"
        print(f"{task.id:<5} {status:<12} {task.title[:30]:<30}")
    print()

    # Update task
    print("[Demo] Updating task 2 title")
    cli.store.update_task(2, title="Write Project Report")
    task2 = cli.store._find_task(2)
    print(f"  Updated: ID={task2.id}, Title={task2.title}\n")

    # Delete task
    print("[Demo] Deleting task 2")
    deleted = cli.store.delete_task(2)
    print(f"  Deleted: ID={deleted.id}, Title={deleted.title}\n")

    # Final view
    print("[Demo] Final task list:")
    tasks = cli.store.get_all_tasks()
    print(f"\n{'ID':<5} {'Status':<12} {'Title':<30}")
    print("-" * 50)
    for task in tasks:
        status = "Completed" if task.completed else "Pending"
        print(f"{task.id:<5} {status:<12} {task.title[:30]:<30}")
    print()

    print("=== DEMO COMPLETE ===")
    print("\nTo run the interactive application, use:")
    print("  uv run python -m todo_cli.main")


if __name__ == "__main__":
    demo_add_and_view()
