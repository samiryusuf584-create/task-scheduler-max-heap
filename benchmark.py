"""Simple benchmark for insertion and extraction using the custom MaxHeap."""

import random
import time
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from max_heap import MaxHeap, Task


def benchmark(size: int, seed: int = 42) -> tuple[float, float]:
    random.seed(seed)
    priorities = [random.randint(1, 1000) for _ in range(size)]

    heap = MaxHeap()
    start = time.perf_counter()
    for index, priority in enumerate(priorities):
        heap.insert(Task(f"Task-{index}", priority))
    insertion_seconds = time.perf_counter() - start

    start = time.perf_counter()
    while not heap.is_empty():
        heap.extract_max()
    extraction_seconds = time.perf_counter() - start

    return insertion_seconds, extraction_seconds


if __name__ == "__main__":
    print("Task Scheduler Benchmark")
    print("-" * 68)
    print(f"{'Tasks':>10} | {'Insert (s)':>16} | {'Extract all (s)':>18}")
    print("-" * 68)
    for n in (100, 1_000, 5_000, 10_000, 20_000):
        insert_time, extract_time = benchmark(n)
        print(f"{n:>10,} | {insert_time:>16.6f} | {extract_time:>18.6f}")
    print("\nTimes depend on your machine and current system load.")
