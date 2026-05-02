#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   maze_generator.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/17 17:18:23 by junruan             #+#    #+#            #
#   Updated: 2026/04/30 10:46:24 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random
from mazegen.constants import ALL_WALLS
from mazegen.constants import DX, DY, DIRECTIONS, OPPOSITE
from mazegen.pattern42 import get_42_cells
from mazegen.solver import solve_bfs, path_to_directions
from mazegen.validator import has_3x3_open_area


class MazeGenerator:
    """Generate and represent a rectangular maze.

    The maze is represented as a 2D list of integers where each bit
    encodes the presence of a wall (see module-level constants).

    Args:
        width: Maze width in cells.
        height: Maze height in cells.
        entry: (x, y) coordinate of the entry cell.
        exit_: (x, y) coordinate of the exit cell.
        perfect: If True, generate a perfect maze (no loops).
        seed: Optional random seed for reproducible mazes.

    Attributes:
        grid: 2D list of wall bitmasks for each cell.
        visited: Cells visited during carving (includes sealed).
        path: BFS solution path from entry to exit.
        sealed: Cells kept as walls to render the '42' pattern.
            Empty set if the maze is too small for the pattern.
    """
    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit_: tuple[int, int],
        perfect: bool,
        seed: int | None = None,
    ) -> None:
        self.width = width
        self.height = height
        self.entry = entry
        self.exit_ = exit_
        self.perfect = perfect
        self.seed = seed

        self._validate_config()
        self.visited: set[tuple[int, int]] = set()
        self.grid = self._create_grid()
        self.generate()
        self.path = solve_bfs(self.grid, self.entry, self.exit_)

    def _in_bounds(self, point: tuple[int, int]) -> bool:
        """Return True if ``point`` is inside the maze bounds.

        Args:
            point: Tuple of (x, y).

        Returns:
            True if the coordinates are within [0, width) x [0, height).
        """

        x, y = point
        return 0 <= x < self.width and 0 <= y < self.height

    def _validate_config(self) -> None:
        """Validate constructor parameters; raise ValueError on errors."""

        if self.width <= 0 or self.height <= 0:
            raise ValueError("width and height should be a positive value")
        if not self._in_bounds(self.entry):
            raise ValueError("entry is not inside the maze bounds")
        if not self._in_bounds(self.exit_):
            raise ValueError("exit is not inside the maze bounds")
        if self.entry == self.exit_:
            raise ValueError("entry and exit should be different")

    def _create_grid(self) -> list[list[int]]:
        """Create and return an initial grid filled with all walls.

        Returns:
            A height x width 2D list where every cell has all walls set.
        """

        maze: list[list[int]] = []

        for _ in range(self.height):
            row: list[int] = []
            for _ in range(self.width):
                row.append(ALL_WALLS)
            maze.append(row)

        return maze

    def _remove_wall(self, x: int, y: int, direction: int) -> None:
        """Remove the wall between cell (x, y) and its neighbor.

        Args:
            x: X coordinate of the source cell.
            y: Y coordinate of the source cell.
            direction: One of NORTH/EAST/SOUTH/WEST indicating which wall
                to remove from the source cell towards the neighbor.

        Raises:
            ValueError: If the neighbor cell is out of bounds.
        """

        nx = x + DX[direction]
        ny = y + DY[direction]

        if not (0 <= nx < self.width and 0 <= ny < self.height):
            raise ValueError("Neighbor is out of bounds")

        self.grid[y][x] &= ~direction
        self.grid[ny][nx] &= ~OPPOSITE[direction]

    def _get_unvisited_neighbors(self, x: int, y: int) -> list[int]:
        """Return a list of directions that lead to unvisited neighbor cells.

        Args:
            x: X coordinate of the current cell.
            y: Y coordinate of the current cell.

        Returns:
            A list of direction constants for neighbors not yet visited.
        """

        neighbors: list[int] = []

        for direction in DIRECTIONS:
            nx = x + DX[direction]
            ny = y + DY[direction]

            if 0 <= nx < self.width and 0 <= ny < self.height:
                if (nx, ny) not in self.visited:
                    neighbors.append(direction)

        return neighbors

    def _carve(self, start_x: int, start_y: int) -> None:
        """Carve passages from (start_x, start_y) using iterative DFS.

        Uses an explicit stack rather than Python recursion to avoid
        hitting the recursion limit on large mazes.
        """

        stack = [(start_x, start_y)]
        self.visited.add((start_x, start_y))

        while stack:
            x, y = stack[-1]
            unvisited = self._get_unvisited_neighbors(x, y)
            random.shuffle(unvisited)

            carved = False

            for direction in unvisited:
                nx = x + DX[direction]
                ny = y + DY[direction]
                if (nx, ny) not in self.visited:
                    self._remove_wall(x, y, direction)
                    self.visited.add((nx, ny))
                    stack.append((nx, ny))
                    carved = True
                    break

            if not carved:
                stack.pop()

    def generate(self) -> list[list[int]]:
        """Generate the maze and store the result in self.grid.

        Seeds the RNG, attempts to seal the centered '42' pattern
        (skipped with a printed warning if the maze is too small),
        carves passages via iterative DFS from the entry cell, optionally
        adds loops when not perfect, and validates against forbidden 3x3
        open areas.

        Returns:
            The generated grid as a 2D list of wall bitmasks.

        Raises:
            ValueError: If the '42' pattern overlaps entry/exit, or the
                generated maze contains a forbidden 3x3 open area.
        """

        if self.seed is not None:
            random.seed(self.seed)

        try:
            self.sealed = get_42_cells(self.width, self.height)
        except ValueError as e:
            print(f"Error: '42' pattern skipped - {e}")
            self.sealed = set()
        if self.entry in self.sealed or self.exit_ in self.sealed:
            raise ValueError("'42' pattern overlaps entry or exit")
        self.visited.update(self.sealed)

        start_x, start_y = self.entry
        self._carve(start_x, start_y)
        if not self.perfect:
            self._add_loops()

        if has_3x3_open_area(self.grid):
            raise ValueError("Maze contains a forbidden 3x3 open area")

        return self.grid

    def _add_loops(self) -> None:
        """Randomly remove additional walls to create loops.

        This modifies the grid in-place. Sealed cells are preserved.
        """

        num_extra = int(self.height * self.width * 0.1)

        for _ in range(num_extra):
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            direction = random.choice(DIRECTIONS)
            nx = x + DX[direction]
            ny = y + DY[direction]
            if not (0 <= nx < self.width and 0 <= ny < self.height):
                continue
            if (x, y) in self.sealed or (nx, ny) in self.sealed:
                continue
            if self.grid[y][x] & direction:
                self._remove_wall(x, y, direction)

    def path_solution(self) -> str:
        """Return the computed BFS solution as a directions string.

        Returns:
            str: Concatenated direction letters (e.g. 'NESW') representing
                the path from `entry` to `exit` previously computed by
                `solve_bfs` during generation.
        """

        return path_to_directions(self.path)
