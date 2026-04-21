#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   maze_generator.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/17 17:18:23 by junruan             #+#    #+#            #
#   Updated: 2026/04/21 17:12:11 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random
from collections import deque
from pattern42 import get_42_cells

NORTH = 1
EAST = 2
SOUTH = 4
WEST = 8
ALL_WALLS = NORTH | EAST | SOUTH | WEST

DX = {NORTH: 0, EAST: 1, SOUTH: 0, WEST: -1}
DY = {NORTH: -1, EAST: 0, SOUTH: 1, WEST: 0}
DIRECTIONS = [NORTH, EAST, SOUTH, WEST]
OPPOSITE = {NORTH: SOUTH, EAST: WEST, SOUTH: NORTH, WEST: EAST}


class MazeGenerator:
    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit: tuple[int, int],
        perfect: bool,
        seed: int | None = None,
    ) -> None:
        self.width = width
        self.height = height
        self.entry = entry
        self.exit = exit
        self.perfect = perfect
        self.seed = seed

        self._validate_config()
        self.visited: set[tuple[int, int]] = set()
        self.grid = self._create_grid()
        self.generate()
        self.path = self._bfs()

    def _in_bounds(self, point: tuple[int, int]) -> bool:
        x, y = point
        return 0 <= x < self.width and 0 <= y < self.height

    def _validate_config(self) -> None:
        if self.width <= 0 or self.height <= 0:
            raise ValueError("width and height should be a positive value")
        if not self._in_bounds(self.entry):
            raise ValueError("entry is not inside the maze bounds")
        if not self._in_bounds(self.exit):
            raise ValueError("exit is not inside the maze bounds")
        if self.entry == self.exit:
            raise ValueError("entry and exit should be different")

    def _create_grid(self) -> list[list[int]]:
        maze: list[list[int]] = []

        for _ in range(self.height):
            row: list[int] = []
            for _ in range(self.width):
                row.append(ALL_WALLS)
            maze.append(row)

        return maze

    def _remove_wall(self, x: int, y: int, direction: int) -> None:
        nx = x + DX[direction]
        ny = y + DY[direction]

        if not (0 <= nx < self.width and 0 <= ny < self.height):
            raise ValueError("Neighbor is out of bounds")

        self.grid[y][x] &= ~direction
        self.grid[ny][nx] &= ~OPPOSITE[direction]

    def _get_unvisited_neighbors(self, x: int, y: int) -> list[int]:
        neighbors: list[int] = []

        for direction in DIRECTIONS:
            nx = x + DX[direction]
            ny = y + DY[direction]

            if 0 <= nx < self.width and 0 <= ny < self.height:
                if (nx, ny) not in self.visited:
                    neighbors.append(direction)

        return neighbors

    def _carve(self, x: int, y: int) -> None:
        self.visited.add((x, y))
        unvisited = self._get_unvisited_neighbors(x, y)
        random.shuffle(unvisited)
        for direction in unvisited:
            nx = x + DX[direction]
            ny = y + DY[direction]
            if (nx, ny) not in self.visited:
                self._remove_wall(x, y, direction)
                self._carve(nx, ny)

    def generate(self) -> list[list[int]]:
        if self.seed is not None:
            random.seed(self.seed)

        try:
            self.sealed = get_42_cells(self.width, self.height)
        except ValueError as e:
            print(f"Error: '42' pattern skipped - {e}")
            self.sealed = set()
        if self.entry in self.sealed or self.exit in self.sealed:
            raise ValueError("'42' pattern overlaps entry or exit")
        self.visited.update(self.sealed)

        start_x, start_y = self.entry
        self._carve(start_x, start_y)
        if not self.perfect:
            self._add_loops()

        if self.has_3x3_open_area():
            raise ValueError("Maze contains a forbidden 3x3 open area")

        return self.grid

    def _add_loops(self) -> None:
        num_extra = int(self.height * self.width * 0.1)

        for _ in range(num_extra):
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)
            direction = random.choice(DIRECTIONS)
            nx = x + DX[direction]
            ny = y + DY[direction]
            if (x, y) in self.sealed or (nx, ny) in self.sealed:
                continue
            if 0 <= nx < self.width and 0 <= ny < self.height:
                if self.grid[y][x] & direction:
                    self._remove_wall(x, y, direction)

    def has_3x3_open_area(self) -> bool:
        for y in range(self.height - 2):
            for x in range(self.width - 2):
                all_open = True
                for dy in range(3):
                    for dx in range(3):
                        cell_x = x + dx
                        cell_y = y + dy
                        if dx < 2:
                            if self.grid[cell_y][cell_x] & EAST:
                                all_open = False
                                break
                        if dy < 2:
                            if self.grid[cell_y][cell_x] & SOUTH:
                                all_open = False
                if all_open:
                    return True

        return False

    def save_to_file(self, filename: str) -> None:
        maze = self.grid
        with open(filename, "w") as f:
            for row in maze:
                row_str = "".join(format(cell, "X") for cell in row)
                f.write(f"{row_str}\n")
            f.write("\n")
            entry_x, entry_y = self.entry
            f.write(f"{entry_x},{entry_y}\n")
            exit_x, exit_y = self.exit
            f.write(f"{exit_x},{exit_y}\n")
            f.write(f"{self.path_solution()}\n")

    def _bfs(self) -> list[tuple[int, int]]:
        queue = deque([self.entry])
        visited = {self.entry}
        parent: dict[tuple[int, int], tuple[int, int] | None] = {
            self.entry: None
        }
        while queue:
            current = queue.popleft()
            if current == self.exit:
                break
            x, y = current
            for direction in DIRECTIONS:
                if self.grid[y][x] & direction:
                    continue

                nx = x + DX[direction]
                ny = y + DY[direction]

                if (nx, ny) in visited:
                    continue

                visited.add((nx, ny))
                parent[(nx, ny)] = current
                queue.append((nx, ny))

        if self.exit not in parent:
            raise ValueError("Exit is not reachable from entry")

        path = []
        node: tuple[int, int] | None = self.exit
        while node is not None:
            path.append(node)
            node = parent[node]

        path.reverse()
        return path

    def path_solution(self) -> str:
        path = self.path
        solution = []
        for i in range (len(path) - 1):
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
                    f"Non-adjacent cells in path: {path[i]} -> {path[i+1]}"
                )

        solution_str = "".join(solution)
        return solution_str

