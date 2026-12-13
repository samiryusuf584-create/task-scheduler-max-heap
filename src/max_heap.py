"""A max-heap implementation for priority-based task scheduling."""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass(order=False)
class Task:
    """A task with a name and an integer priority (larger means more urgent)."""

    name: str
    priority: int
    description: str = ""
    _sequence: int = field(default=0, repr=False, compare=False)

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Task name cannot be empty.")
        if not isinstance(self.priority, int):
            raise TypeError("Task priority must be an integer.")


class MaxHeap:
    """Array-based max heap. Higher priority is removed first.

    Tasks with equal priorities are handled in insertion order (FIFO).
    """

    def __init__(self) -> None:
        self._items: List[Task] = []
        self._next_sequence = 0

    def __len__(self) -> int:
        return len(self._items)

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def _higher(self, a: Task, b: Task) -> bool:
        if a.priority != b.priority:
            return a.priority > b.priority
        return a._sequence < b._sequence

    def _swap(self, i: int, j: int) -> None:
        self._items[i], self._items[j] = self._items[j], self._items[i]

    def _sift_up(self, index: int) -> None:
        while index > 0:
            parent = (index - 1) // 2
            if not self._higher(self._items[index], self._items[parent]):
                break
            self._swap(index, parent)
            index = parent

    def _sift_down(self, index: int) -> None:
        size = len(self._items)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            largest = index

            if left < size and self._higher(self._items[left], self._items[largest]):
                largest = left
            if right < size and self._higher(self._items[right], self._items[largest]):
                largest = right

            if largest == index:
                break

            self._swap(index, largest)
            index = largest

    def insert(self, task: Task) -> None:
        """Insert a task in O(log n) time."""
        if not isinstance(task, Task):
            raise TypeError("insert() expects a Task object.")
        task._sequence = self._next_sequence
        self._next_sequence += 1
        self._items.append(task)
        self._sift_up(len(self._items) - 1)

    def peek(self) -> Optional[Task]:
        """Return the highest-priority task without removing it, in O(1)."""
        return self._items[0] if self._items else None

    def extract_max(self) -> Optional[Task]:
        """Remove and return the highest-priority task in O(log n)."""
        if not self._items:
            return None

        if len(self._items) == 1:
            return self._items.pop()

        maximum = self._items[0]
        self._items[0] = self._items.pop()
        self._sift_down(0)
        return maximum

    def remove(self, task_name: str) -> Optional[Task]:
        """Remove the first task matching task_name in O(n) search + O(log n) repair."""
        index = next(
            (i for i, task in enumerate(self._items) if task.name == task_name),
            None,
        )
        if index is None:
            return None

        removed = self._items[index]
        last = self._items.pop()
        if index < len(self._items):
            self._items[index] = last
            parent = (index - 1) // 2
            if index > 0 and self._higher(self._items[index], self._items[parent]):
                self._sift_up(index)
            else:
                self._sift_down(index)
        return removed

    def get_tasks(self) -> List[Task]:
        """Return a sorted snapshot without modifying the heap."""
        return sorted(self._items, key=lambda task: (-task.priority, task._sequence))

    def validate(self) -> bool:
        """Return True if the max-heap property holds for every parent-child pair."""
        for child in range(1, len(self._items)):
            parent = (child - 1) // 2
            if self._higher(self._items[child], self._items[parent]):
                return False
        return True
