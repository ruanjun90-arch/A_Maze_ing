*This project has been created as part of the 42 curriculum by juruan and yoantoin.*

# A-Maze-ing



## Description

A-Maze-ing is a Python 3 maze generator and interactive ASCII visualizer.
Given a configuration file, it generates a rectangular maze (perfect or
imperfect), embeds the centered "42" logo as sealed cells, computes the
shortest path from entry to exit, writes the solved maze to disk in the
project's required format, and launches an interactive terminal viewer
with multiple color themes.

The goal of the project is to practice idiomatic Python (type hints,
docstrings, modular design), to implement and reason about classic graph
algorithms (DFS for carving, BFS for solving), and to deliver a small but
complete piece of software with a clean CLI, validated input, and
reproducible output.

## Instructions

### Requirements

- Python 3.10 or newer
- A terminal supporting 24-bit (truecolor) ANSI escape codes for the
  intended color rendering. Most modern terminals work out of the box
  (iTerm2, GNOME Terminal, Windows Terminal, recent macOS Terminal).

No third-party runtime dependencies.

### Installation

```bash
git clone  a_maze_ing
cd a_maze_ing
python3 -m venv venv
source venv/bin/activate
```

The project can also be installed as a pip package — see
`wheel_package/` for the distribution and instructions.

### Execution

```bash
python a_maze_ing.py config.txt
```


The program parses the config, generates the maze, writes the solved
maze to the output file specified in the config, then displays the
maze and launches the interactive menu:
```
=== A-Maze-ing ===
1. Re-generate a new maze
2. Show/Hide path
3. Change maze colors
4. Quit
```
Selecting `3` opens a sub-menu to pick one of four named themes
(`blue_orange`, `sage_rose`, `purple_yellow`, `green_peach`) or a
random one.

### Linting and type-checking

```bash
flake8 .
mypy --strict .
```

Both pass cleanly on the current codebase. A `Makefile` is provided
to run them in one command.

## Configuration file format

A plain-text key-value file. Example:
```
width=20
height=15
entry=0,0
exit=19,14
perfect=true
seed=42
output_file=maze.txt
```

| Key           | Type   | Required | Description                                 |
| ------------- | ------ | -------- | ------------------------------------------- |
| `width`       | int    | yes      | Maze width in cells (positive)              |
| `height`      | int    | yes      | Maze height in cells (positive)             |
| `entry`       | x,y    | yes      | Entry cell coordinates                      |
| `exit`        | x,y    | yes      | Exit cell coordinates (must differ from entry) |
| `perfect`     | bool   | yes      | `true` for perfect maze, `false` to add loops |
| `seed`        | int    | no       | RNG seed for reproducible mazes             |
| `output_file` | string | yes      | Path of the file the solved maze is written to |

Coordinate system: `x` grows rightward, `y` grows downward (screen
convention). The cell `(0, 0)` is the top-left corner.

## Output file format

The output file produced by a run contains:

1. The maze grid, one row per line, each cell as an uppercase hex digit
   encoding its closed-wall bitmask
2. A blank line
3. Entry coordinates as `x,y` on their own line
4. Exit coordinates as `x,y` on their own line
5. The solution as a string of `N` / `E` / `S` / `W` characters

## Maze generation algorithm

The carving uses an **iterative depth-first search with an explicit
stack**:

1. Start with all walls present in every cell.
2. Push the entry cell onto the stack and mark it visited.
3. While the stack is non-empty:
   - Look at the top cell and collect its unvisited neighbors.
   - If at least one exists, pick one at random, knock down the wall
     between the current cell and the chosen neighbor, mark the
     neighbor visited, and push it onto the stack.
   - Otherwise, pop the stack (backtrack).
4. After carving, if the maze is requested as imperfect, randomly
   remove a number of additional walls (~10% of total cells) to
   create cycles. Sealed cells are excluded from this step.
5. The result is validated against forbidden 3×3 fully open regions.

The shortest path between entry and exit is then computed with a
**breadth-first search** (BFS) from `mazegen.solver`.

## Why this algorithm

- **Randomized DFS** is one of the simplest carving algorithms that
  produces a perfect maze in a single pass. It naturally biases the
  output towards long winding corridors, which produces visually
  satisfying mazes for an ASCII viewer.

- **Iterative DFS with an explicit stack**, after originally being
  recursive. Our first implementation used recursive backtracking,
  which is the textbook version of the algorithm and is shorter to
  write. We rewrote it as iterative once we hit `RecursionError` on
  larger mazes (Python's default recursion limit is 1000, and a
  carve on a 50×50 maze can comfortably exceed that depth in the
  worst case). The iterative version using a stack lifts that
  restriction and makes memory usage explicit, at the cost of a few
  more lines of code.

- **BFS for solving** rather than DFS, because BFS guarantees the
  *shortest* path in an unweighted graph, which is the contract the
  project expects.

- **Loop creation** for imperfect mazes is implemented as random
  wall removal post-carving, which is simple, fast, and keeps the
  carving logic and the loop logic decoupled.

## Reusable parts of the code

The project is structured so that the maze logic is independent from
the CLI and the renderer:

- **`mazegen/`** is a self-contained importable package. Anything in
  this package can be reused in another project that needs maze
  generation, BFS pathfinding, or the 3×3 open-area validator. The
  modules expose a clean API:
  - `MazeGenerator(width, height, entry, exit_, perfect, seed)` —
    builds a maze and exposes `.grid`, `.path`, `.sealed`.
  - `solve_bfs(grid, entry, exit_)` — generic BFS over a wall
    bitmask grid.
  - `path_to_directions(path)` — convert any cell sequence to a
    direction string.
  - `has_3x3_open_area(grid)` — generic shape validator.
- **`visualizer_ascii.py`** can be used standalone to render any
  grid that follows the bitmask convention, with any palette dict.
- **`controller.py`** is a thin glue layer; replacing it does not
  affect the rest of the project.

To reuse the package in another project:

```python
from mazegen.maze_generator import MazeGenerator
from mazegen.solver import solve_bfs

m = MazeGenerator(width=20,height=15, entry=(0, 0),
                  exit_=(19, 14), perfect=True)
path = solve_bfs(m.grid, (0, 0), (19, 14))
```

## Project structure
```
├── a_maze_ing.py          # CLI entry point
├── controller.py          # Interactive menu loop
├── visualizer_ascii.py    # ASCII rendering and color palettes
├── mazegen/               # Core maze logic (importable package)
│   ├── __init__.py
│   ├── constants.py       # Wall bitmask flags and movement vectors
│   ├── config_parser.py   # Parses the config file
│   ├── maze_generator.py  # MazeGenerator class (DFS carving + loops)
│   ├── pattern42.py       # Centered "42" logo as sealed cells
│   ├── solver.py          # BFS solver and path-to-directions
│   ├── validator.py       # Forbidden 3×3 open area detector
│   └── writer.py          # Output file writer
├── wheel_package/         # Pip package distribution
├── config.txt             # Sample config
├── Makefile               # Lint, type-check, run
└── README.md
```
## Team and project management

### Roles

- **junruan**: glue script (`a_maze_ing.py`), `MazeGenerator` class
  including DFS carving, BFS solver, output writer, 3×3 forbidden
  region validator, the centered "42" pattern, the ASCII visualizer
  and color palettes, the interactive menu, and type annotations and
  Google-style docstrings across the codebase.
- **yoantoin**: `config_parser.py`, the `Makefile` (install / run /
  debug / lint / clean targets), the pip packaging in
  `wheel_package/`, and shared work on the ASCII visualization.

### Planning and how it evolved

We tracked progress in a shared `TODO.md` at the root of the
repository, organized module by module with a per-task checklist and
a status column (done / in progress / todo / blocked). The file is
bilingual (French / Chinese) so both of us could read it in our
preferred language without translation overhead.

The original plan had three phases:

1. Core algorithm and file I/O (config parser, maze generator,
   writer, validator).
2. Visualization, interactive menu, and the "42" pattern.
3. Packaging, `Makefile`, and documentation.

Phase 1 took roughly as planned. Phase 2 grew larger than expected
once we decided to add multiple color themes and a sub-menu, which
led to refactoring the menu controller into nested functions with
closures. Phase 3 was started in parallel with documentation to
stay on schedule, with the packaging work proceeding while the
README and final docstrings were being written.

### What worked well

- **Splitting the work along clear module boundaries** (`mazegen/`
  vs. CLI/visualization vs. packaging) avoided merge conflicts —
  we never had to resolve a non-trivial git conflict during the
  whole project.
- **The shared `TODO.md`** with bilingual labels and explicit
  per-module ownership made it obvious at any moment who was
  blocked on what, without needing a sync meeting.
- **Defining each module's deliverable as a typed signature**
  early on (e.g. `parse_config(path: str) -> dict`) let the two
  of us work in parallel without stepping on each other's design.
- Enforcing `mypy --strict` from the start caught several
  type-related bugs before they shipped.

### What could be improved

- The maze carving was first written as **recursive DFS**, which we
  had to rewrite as iterative when stack depth became an issue on
  larger mazes. We had actually **flagged this risk in `TODO.md`
  early** ("`_carve` récursif → risque `RecursionError` sur gros
  labyrinthes — à surveiller") but kept the recursive version
  shipped until we hit the error in practice. Acting on the flag
  earlier — by stress-testing with large inputs — would have
  saved a refactor.
- The `palette` dict could have been modeled as a `TypedDict` from
  the start; we currently use `cast()` in a few places to satisfy
  mypy strict mode.
- We started without an explicit list of edge cases for the config
  parser; some validation rules were added late and required
  revisiting earlier code.
- More automated tests (`pytest`) would have caught regressions
  faster during the menu refactor.

### Tools

- **VS Code** as the primary editor.
- **Git + GitHub** for version control and code review.
- **`TODO.md`** at the repository root for bilingual,
  module-scoped progress tracking.
- **`flake8`** for linting; **`mypy --strict`** for type checking.
- **`Makefile`** with `install / run / debug / lint / clean`
  targets for reproducible developer workflow.
- **Python 3.10** virtual environments (`venv`).

## Resources

### References

- Jamis Buck, *"Maze Generation: Recursive Backtracking"* —
  https://weblog.jamisbuck.org/2010/12/27/maze-generation-recursive-backtracking
- Wikipedia: *Maze generation algorithm* —
  https://en.wikipedia.org/wiki/Maze_generation_algorithm
- Eric Matthes, *Python Crash Course* (3rd ed.), No Starch Press —
  used as a general Python reference.
- Python documentation: `typing`, `collections.deque`, `random` —
  https://docs.python.org/3/library/

### How AI was used

AI assistants (Claude) were used during this project for:

- Explaining Python concepts not yet covered by our curriculum at
  the time we needed them — closures and `nonlocal`, `TypedDict`,
  Google-style docstring conventions, the difference between
  recursive and iterative DFS.
- Reviewing code we had already written and pointing out anti-patterns
  (variable name typos, unused imports, missing `break` in nested
  loops, redundant rendering calls in `main`).
- Debugging assistance: when a `mypy --strict` error or a runtime
  behavior was unclear, AI was used to clarify the cause before we
  fixed the code ourselves.

All algorithm logic — DFS carving, BFS solving, the 3×3 open-area
validator, the wall bitmask design, the interactive menu structure —
was written and reasoned through by us. AI was not used to generate
working code; its role was teacher and reviewer. Docstrings were
drafted with AI scaffolding and edited for accuracy by the author.
