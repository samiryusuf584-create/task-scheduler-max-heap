# Project Report: Task Scheduler Using Max Heap

## 1. Introduction

A task scheduler organizes pending tasks and decides which task should be processed next.
When tasks have different urgency levels, a priority queue is a suitable data structure.
This project implements a priority-based scheduler using a Max Heap.

## 2. Problem statement

Given a collection of tasks, each with an integer priority, repeatedly select the task with
the largest priority. The scheduler should also support inserting, previewing, listing, and
removing tasks.

## 3. Objectives

- Understand the array representation of a binary heap.
- Implement Max Heap insertion and extraction.
- Apply a heap to a practical scheduling problem.
- Test correctness and observe runtime behavior.

## 4. Data structure

A Max Heap is a complete binary tree in which every parent has a priority greater than or
equal to the priorities of its children. Therefore, the maximum-priority item is at the root.

For a zero-based array index `i`:

- Parent index = `(i - 1) // 2`
- Left child index = `2 * i + 1`
- Right child index = `2 * i + 2`

## 5. Algorithms

### Insert

1. Append the new task to the end of the array.
2. Compare it with its parent.
3. Swap upward while it has higher priority.
4. Stop when the heap property is restored.

Time complexity: **O(log n)**.

### Extract maximum

1. Save the root task.
2. Move the last task to the root.
3. Remove the last array position.
4. Compare the new root with its children and swap downward as needed.
5. Return the saved maximum task.

Time complexity: **O(log n)**.

### Peek

Return the root without changing the heap.

Time complexity: **O(1)**.

## 6. Complexity analysis

| Operation | Time complexity |
|---|---:|
| Peek | O(1) |
| Insert | O(log n) |
| Extract maximum | O(log n) |
| Display tasks in sorted order | O(n log n) |
| Remove by name | O(n) overall |
| Storage | O(n) |

The heap height is O(log n), which explains the logarithmic cost of sift-up and sift-down.
Removal by name first searches the array, requiring O(n), and then repairs the heap in
O(log n); the linear search dominates.

## 7. Testing

The automated tests cover:

- Empty heap behavior.
- Correct extraction order.
- FIFO behavior for equal priorities.
- Peek without removal.
- Removing existing and missing tasks.
- Heap-property validity after repeated operations.
- Invalid task input.

Run the tests with:

```bash
python -m unittest discover -s tests -v
```

## 8. Performance experiment

Run:

```bash
python benchmark.py
```

The benchmark tests 100, 1,000, 5,000, 10,000, and 20,000 tasks. It records insertion time
and the time required to extract every task. Record the output from your own computer here;
runtime depends on hardware and system load.

| Number of tasks | Insert time (seconds) | Extract-all time (seconds) |
|---:|---:|---:|
| 100 | Run benchmark | Run benchmark |
| 1,000 | Run benchmark | Run benchmark |
| 5,000 | Run benchmark | Run benchmark |
| 10,000 | Run benchmark | Run benchmark |
| 20,000 | Run benchmark | Run benchmark |

Expected theoretical behavior:
- Building the heap by repeated insertion takes O(n log n) in total.
- Extracting all n tasks takes O(n log n) in total.
- Storage grows linearly, O(n).

## 9. Conclusion

The project demonstrates how a Max Heap can efficiently manage tasks by priority.
Insertion and extraction both take logarithmic time, making the heap useful when the
highest-priority item must be selected repeatedly. The implementation also demonstrates
testing, input validation, and empirical performance measurement.

## 10. Possible future improvements

- Add task IDs so duplicate names can be removed unambiguously.
- Add task deadlines and combine deadline with priority.
- Save pending tasks to a JSON file.
- Build a graphical user interface.
