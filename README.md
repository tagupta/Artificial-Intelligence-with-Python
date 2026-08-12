# AI with Python

Learning modern AI by building it in Python — one algorithm at a time.

I'm working through the core ideas behind technologies like large language models, game-playing engines, handwriting recognition, and machine translation. The goal is to understand the concepts by writing it myself: graph search, classification, optimization, reinforcement learning, and whatever comes next.

Plain Python, no shortcuts.

---

## What I've built so far

### Search (`SearchProblem/`)

| File                      | Description                                              |
| ------------------------- | -------------------------------------------------------- |
| `maze.py`                 | Maze solving with BFS, Greedy Best-First, and A\* search |
| `min_max.py`              | Tic-Tac-Toe AI using the minimax algorithm               |
| `maze1.txt` – `maze5.txt` | Sample mazes (`A` = start, `B` = goal, `#` = wall)       |

---

## Run it

Requires Python 3.10+.

**Tic-Tac-Toe (minimax):**

```bash
python SearchProblem/min_max.py
```

**Maze solvers:**

```bash
cd SearchProblem
python maze.py
```

---

## Structure

```
├── SearchProblem/
│   ├── maze.py
│   ├── min_max.py
│   └── maze*.txt
└── README.md
```
