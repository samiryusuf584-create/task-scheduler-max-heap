"""Command-line application for the priority-based task scheduler."""

from max_heap import MaxHeap, Task


def show_menu() -> None:
    print("\n" + "=" * 48)
    print("          TASK SCHEDULER (MAX HEAP)")
    print("=" * 48)
    print("1. Add a task")
    print("2. View pending tasks")
    print("3. Execute highest-priority task")
    print("4. Remove a task by name")
    print("5. View next task")
    print("6. Exit")
    print("-" * 48)


def read_priority() -> int:
    while True:
        raw = input("Priority (integer; larger = more urgent): ").strip()
        try:
            return int(raw)
        except ValueError:
            print("Please enter a valid integer.")


def run() -> None:
    scheduler = MaxHeap()
    print("Welcome! Tasks with higher priority are executed first.")

    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            name = input("Task name: ").strip()
            description = input("Description (optional): ").strip()
            priority = read_priority()
            try:
                scheduler.insert(Task(name=name, priority=priority, description=description))
                print(f"Added: {name} (priority {priority}).")
            except (ValueError, TypeError) as error:
                print(f"Could not add task: {error}")

        elif choice == "2":
            tasks = scheduler.get_tasks()
            if not tasks:
                print("No pending tasks.")
            else:
                print("\nPending tasks (highest priority first):")
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task.name} | Priority: {task.priority}"
                          + (f" | {task.description}" if task.description else ""))

        elif choice == "3":
            task = scheduler.extract_max()
            if task is None:
                print("There are no tasks to execute.")
            else:
                print(f"Executing: {task.name} (priority {task.priority})")
                print("Task completed.")

        elif choice == "4":
            name = input("Enter the exact task name to remove: ").strip()
            removed = scheduler.remove(name)
            print(f"Removed: {removed.name}." if removed else "Task not found.")

        elif choice == "5":
            task = scheduler.peek()
            if task is None:
                print("There are no pending tasks.")
            else:
                print(f"Next task: {task.name} (priority {task.priority})")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Choose a number from 1 to 6.")


if __name__ == "__main__":
    run()
