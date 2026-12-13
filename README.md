# Task Scheduler Using Max Heap

A command-line task scheduler implemented in Python using a **Max Heap built from scratch**.
The scheduler always selects the task with the highest priority. If two tasks have the same
priority, the task added first is selected first (FIFO tie-breaking).

## Features

- Add tasks with a name, description, and integer priority.
- View pending tasks in priority order.
- Execute (extract) the highest-priority task.
- Preview the next task without removing it.
- Remove a task by its exact name.
- Validate the Max Heap property.
- Unit tests and a small performance benchmark.

## Project structure

```text
task-scheduler-max-heap/
├── src/
│   ├── max_heap.py
│   └── scheduler.py
├── tests/
│   └── test_max_heap.py
├── reports/
│   └── project_report.md
├── benchmark.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

- Python 3.9 or newer
- No third-party packages are required.

## Run the application

From the project root:

```bash
python src/scheduler.py
```

Choose an option from the menu and follow the prompts. A larger integer means a higher priority.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Run the benchmark

```bash
python benchmark.py
```

The benchmark measures the time required to insert all tasks and then extract all tasks
for several input sizes. Results vary by computer and system load.

## Max Heap design

The heap is stored in a Python list. For an element at index `i`:

- Parent: `(i - 1) // 2`
- Left child: `2 * i + 1`
- Right child: `2 * i + 2`

The root (index `0`) always contains the highest-priority task.

### Main operations and complexity

| Operation | Time complexity | Explanation |
|---|---:|---|
| Peek highest priority | O(1) | Read the root |
| Insert | O(log n) | Add at the end, then sift up |
| Extract maximum | O(log n) | Replace root with last item, then sift down |
| View sorted tasks | O(n log n) | Sort a snapshot; heap is unchanged |
| Remove by task name | O(n) | Linear search, then O(log n) repair |

Space complexity is **O(n)** for storing `n` tasks.

## Design decisions

1. The heap implementation is written manually instead of using `heapq`, so the data structure
   and its operations are visible for algorithm analysis.
2. Higher integer priorities are treated as more urgent.
3. Equal-priority tasks use FIFO order to make behavior predictable.
4. Removing a task by name uses a linear search because this educational project does not
   maintain an additional name-to-index map.

## Example

Add these tasks:

| Task | Priority |
|---|---:|
| Read email | 2 |
| Submit assignment | 9 |
| Back up files | 5 |

The execution order will be:

1. Submit assignment (9)
2. Back up files (5)
3. Read email (2)

## GitHub upload

1. Create a new repository on GitHub named `task-scheduler-max-heap`.
2. Extract this project folder on your computer.
3. Open a terminal inside the project folder.
4. Run:

```bash
git init
git add .
git commit -m "Build task scheduler using custom max heap"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/task-scheduler-max-heap.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Author

Add your name, course, and academic year here before publishing.
