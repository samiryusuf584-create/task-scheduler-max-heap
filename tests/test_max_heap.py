import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from max_heap import MaxHeap, Task


class TestMaxHeap(unittest.TestCase):
    def setUp(self):
        self.heap = MaxHeap()

    def test_empty_heap(self):
        self.assertTrue(self.heap.is_empty())
        self.assertIsNone(self.heap.peek())
        self.assertIsNone(self.heap.extract_max())

    def test_extracts_in_priority_order(self):
        for name, priority in [("Email", 2), ("Report", 5), ("Backup", 3)]:
            self.heap.insert(Task(name, priority))
        self.assertEqual(
            [self.heap.extract_max().name for _ in range(3)],
            ["Report", "Backup", "Email"],
        )

    def test_equal_priorities_are_fifo(self):
        self.heap.insert(Task("First", 4))
        self.heap.insert(Task("Second", 4))
        self.assertEqual(self.heap.extract_max().name, "First")
        self.assertEqual(self.heap.extract_max().name, "Second")

    def test_peek_does_not_remove(self):
        self.heap.insert(Task("Urgent", 10))
        self.assertEqual(self.heap.peek().name, "Urgent")
        self.assertEqual(len(self.heap), 1)

    def test_remove_existing_and_missing(self):
        self.heap.insert(Task("A", 1))
        self.heap.insert(Task("B", 9))
        self.assertEqual(self.heap.remove("A").name, "A")
        self.assertIsNone(self.heap.remove("missing"))
        self.assertEqual(self.heap.extract_max().name, "B")

    def test_heap_property_after_operations(self):
        for i in range(30):
            self.heap.insert(Task(f"task-{i}", (i * 7) % 13))
            self.assertTrue(self.heap.validate())
        while not self.heap.is_empty():
            self.heap.extract_max()
            self.assertTrue(self.heap.validate())

    def test_invalid_task(self):
        with self.assertRaises(ValueError):
            Task("   ", 1)
        with self.assertRaises(TypeError):
            Task("Bad priority", "high")


if __name__ == "__main__":
    unittest.main()
