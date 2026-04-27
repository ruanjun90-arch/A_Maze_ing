#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   solver.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/26 16:06:38 by junruan             #+#    #+#            #
#   Updated: 2026/04/27 18:27:14 by junruan            ###   ########.fr      #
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

    Args:
        grid (list[list[int]]): 2D grid of wall bitmasks. A wall bit
            set in a cell blocks movement in that direction.
        entry (tuple[int, int]): Starting cell coordinates as (x, y).
        exit_ (tuple[int, int]): Target cell coordinates as (x, y).

    Returns:
        list[tuple[int, int]]: Ordered list of coordinates from entry to exit
            (inclusive). Each element is an (x, y) tuple.

    Raises:
        ValueError: If the exit is not reachable from the entry.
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
    """Convert a path (sequence of adjacent cells) into directions.

    The returned string contains single-letter compass directions:
    'N', 'E', 'S', 'W' corresponding to each step from one cell to
    the next.

    Args:
        path (list[tuple[int, int]]): Sequence of adjacent coordinates
            as (x, y) tuples.

    Returns:
        str: Concatenated direction letters representing the path.

    Raises:
        ValueError: If two consecutive cells in `path` are not adjacent.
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
