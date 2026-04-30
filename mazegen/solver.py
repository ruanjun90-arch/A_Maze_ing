#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   solver.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/26 16:06:38 by junruan             #+#    #+#            #
#   Updated: 2026/04/30 10:34:16 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from collections import deque
from mazegen.constants import DIRECTIONS, DX, DY


def solve_bfs(
    grid: list[list[int]],
    entry: tuple[int, int],
    exit_: tuple[int, int],
) -> list[tuple[int, int]]:
    """Find the shortest path from entry to exit using breadth-first search.

    BFS guarantees the returned path has the minimum number of steps among
    all paths connecting entry to exit. Movement between two adjacent cells
    is blocked when the wall bit on the relevant side is set in the source
    cell's bitmask.

    Args:
        grid: 2D grid of wall bitmasks indexed as grid[y][x]. Each cell
            stores a combination of NORTH/EAST/SOUTH/WEST flags marking
            its closed walls.
        entry: Starting cell as (x, y).
        exit_: Target cell as (x, y). Trailing underscore avoids
            shadowing the built-in exit().

    Returns:
        Ordered list of (x, y) tuples from entry to exit, both inclusive.
        Length is 1 when entry == exit_.

    Raises:
        ValueError: If exit_ is not reachable from entry (disconnected
            regions, or all paths blocked by walls).
    """
    queue: deque[tuple[int, int]] = deque([entry])
    visited: set[tuple[int, int]] = {entry}
    parent: dict[tuple[int, int], tuple[int, int] | None] = {
        entry: None
    }

    while queue:
        current = queue.popleft()
        if current == exit_:
            break
        x, y = current
        for direction in DIRECTIONS:
            if grid[y][x] & direction:
                continue
            nx = x + DX[direction]
            ny = y + DY[direction]
            if (nx, ny) in visited:
                continue

            visited.add((nx, ny))
            parent[(nx, ny)] = current
            queue.append((nx, ny))

    if exit_ not in parent:
        raise ValueError("Exit is not reachable from entry")

    path: list[tuple[int, int]] = []
    node: tuple[int, int] | None = exit_

    while node is not None:
        path.append(node)
        node = parent[node]

    path.reverse()
    return path


def path_to_directions(path: list[tuple[int, int]]) -> str:
    """Convert a sequence of adjacent cells into a direction string.

    Each step between two consecutive cells is encoded as one of
    'N', 'E', 'S', 'W'. The coordinate system follows screen
    conventions: x grows rightward (E), y grows downward (S). So
    a step from (0, 0) to (0, 1) is 'S', not 'N'.

    Args:
        path: Sequence of (x, y) cells. Consecutive cells must be
            orthogonally adjacent (differ by exactly 1 in x or y,
            not both).

    Returns:
        Concatenated direction letters, one per step. Empty string
        when path has 0 or 1 element (no steps to take).

    Raises:
        ValueError: If two consecutive cells in path differ by more
            than one cell, or differ in both x and y (diagonal move).
    """
    solution: list[str] = []

    for i in range(len(path) - 1):
        x1, y1 = path[i]
        x2, y2 = path[i + 1]

        dx = x2 - x1
        dy = y2 - y1

        if dx == 1 and dy == 0:
            solution.append("E")
        elif dx == -1 and dy == 0:
            solution.append("W")
        elif dx == 0 and dy == 1:
            solution.append("S")
        elif dx == 0 and dy == -1:
            solution.append("N")
        else:
            raise ValueError(
                f"Non-adjacent cells in path: {path[i]} -> {path[i + 1]}"
            )

    return "".join(solution)
