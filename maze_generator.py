#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   maze_generator.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/17 17:18:23 by junruan             #+#    #+#            #
#   Updated: 2026/04/18 14:25:53 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random

NORTH = 1   # 0001
EAST = 2    # 0010
SOUTH = 4   # 0100
WEST = 8    # 1000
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

        self.visited: set[tuple[int, int]] = set()
        self.grid = self._create_grid()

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

        start_x, start_y = self.entry
        self._carve(start_x, start_y)
        return self.grid


    def save_to_file(self, filename: str)->None:
        maze = self.grid
        with open(filename, "w") as f:
            for row in maze:
                row = "".join(format(cell, "X") for cell in row)
                f.write(row + "\n")


if __name__ == "__main__":
    maze = MazeGenerator(10, 15, (0, 0), (9, 14), True, seed=42)
    maze.generate()
    maze.save_to_file("maze.txt")
