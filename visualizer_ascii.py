#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   visualizer_ascii.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/27 08:50:23 by juruan              #+#    #+#            #
#   Updated: 2026/04/28 12:33:36 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from mazegen.constants import NORTH, WEST, EAST, SOUTH
import random


def rgb(r: int, g: int, b: int, text: str) -> str:
    return f"\033[38;2;{r};{g};{b}m{text}\033[0m"


PALETTES = [
    {
        "wall": (108, 122, 137),
        "path": (196, 154, 108)  # "blue_orange"
    },
    {
        "wall": (176, 122, 122),
        "path": (122, 143, 122)  # "sage_rose"
    },
    {
        "wall": (199, 169, 123),
        "path": (111, 138, 141)  # "purple_yellow"
    },
    {
        "wall": (111, 143, 139),
        "path": (196, 138, 122)  # "green_peach"
    },
]

palette = random.choice(PALETTES)

WALL = palette["wall"]
PATH = palette["path"]
PATTERN = rgb(*WALL, "X")


def maze_to_ascii(
    grid: list[list[int]],
    entry: tuple[int, int],
    exit_: tuple[int, int],
    path: list[tuple[int, int]] | None = None,
    pattern_cells: set[tuple[int, int]] | None = None
) -> str:
    H = len(grid)
    W = len(grid[0])

    canvas_rows = 2 * H + 1
    canvas_cols = 4 * W + 1
    canvas = [[' '] * canvas_cols for _ in range(canvas_rows)]

    for gy in range(H + 1):
        for gx in range(W + 1):
            canvas[2 * gy][4 * gx] = rgb(*WALL, "*")

    for gy in range(H):
        for gx in range(W):
            if grid[gy][gx] & NORTH:
                for i in range(1, 4):
                    canvas[gy * 2][gx * 4 + i] = rgb(*WALL, "=")

    for gy in range(H):
        for gx in range(W):
            if grid[gy][gx] & WEST:
                canvas[gy * 2 + 1][gx * 4] = rgb(*WALL, "║")

    for gy in range(H):
        if grid[gy][W - 1] & EAST:
            canvas[2 * gy + 1][4 * W] = rgb(*WALL, "║")

    for gx in range(W):
        if grid[H - 1][gx] & SOUTH:
            for i in range(1, 4):
                canvas[2 * H][4 * gx + i] = rgb(*WALL, "=")

    pattern_set = set(pattern_cells or [])
    path_set = set(path or [])

    for gy in range(H):
        for gx in range(W):
            if (gx, gy) == entry:
                char = "\033[32m♥\033[0m"
            elif (gx, gy) == exit_:
                char = "\033[31m♥\033[0m"
            elif (gx, gy) in pattern_set:
                char = PATTERN
            elif (gx, gy) in path_set:
                char = rgb(*PATH, ".")
            else:
                char = ' '
            canvas[2 * gy + 1][4 * gx + 2] = char

    return '\n'.join(''.join(row) for row in canvas)
