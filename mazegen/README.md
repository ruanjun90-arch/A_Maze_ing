# Maze Generator (mazegen)

## Overview

`mazegen` is a reusable maze generation module designed for the A-Maze-ing project.
It provides a simple interface to generate, access, and solve mazes programmatically.

The generator is based on a **recursive backtracking (DFS)** algorithm, producing valid mazes with optional perfect structure.

---

## Installation (local use)

```bash
pip install .
```

or simply import directly from the project:

```python
from mazegen.maze_generator import MazeGenerator
```

---

## Basic Usage

```python
from mazegen.maze_generator import MazeGenerator

gen = MazeGenerator(
    width=20,
    height=15,
    entry=(0, 0),
    exit_=(19, 14),
    perfect=True,
    seed=42
)

maze = gen.maze          # 2D structure of cells
path = gen.path          # shortest path from entry to exit
```

---

## Parameters

| Parameter | Type            | Description                               |
| --------- | --------------- | ----------------------------------------- |
| width     | int             | Number of columns                         |
| height    | int             | Number of rows                            |
| entry     | tuple[int, int] | Entry coordinates (x, y)                  |
| exit_     | tuple[int, int] | Exit coordinates (x, y)                   |
| perfect   | bool            | Whether the maze is perfect (single path) |
| seed      | int (optional)  | Random seed for reproducibility           |

---

## Features

* Random maze generation
* Reproducible output using a seed
* Valid structure (no isolated cells, consistent walls)
* Shortest path computation (BFS)

---

## Algorithm

The generator uses **recursive backtracking (Depth-First Search)**:

* Start from entry
* Randomly explore unvisited neighbors
* Remove walls between cells
* Backtrack when no neighbors remain

This approach guarantees:

* Full connectivity
* Efficient generation
* Natural maze structure

---

## Limitations

* Uses recursion → limited by Python recursion depth
* Large mazes may raise `RecursionError`
* Recommended maximum size: ~40×40 for stable execution

---

## Reusability

This module is designed to be:

* Importable in other Python projects
* Independent from file output and visualization
* Compatible with future extensions (alternative algorithms, display layers)

---

## Notes

The internal maze structure is not identical to the output file format (hex encoding),
but provides direct access to walls and paths for further processing.
