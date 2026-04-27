#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   visualizer_ascii.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/27 08:50:23 by juruan              #+#    #+#            #
#   Updated: 2026/04/27 22:40:56 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from mazegen.constants import NORTH, WEST, EAST, SOUTH
import random


PALETTES = [
    {
        "wall": "\033[34m",   # 蓝
        "path": "\033[33m",   # 黄（对比强）
    },
    {
        "wall": "\033[35m",   # 紫
        "path": "\033[36m",   # 青（对比舒服）
    },
    {
        "wall": "\033[32m",   # 绿
        "path": "\033[31m",   # 红（强对比）
    },
    {
        "wall": "\033[90m",   # 灰
        "path": "\033[97m",   # 白（极简风）
    },
]

palette = random.choice(PALETTES)

WALL = palette["wall"]
PATH = palette["path"]
RESET = "\033[0m"
PATTERN_COLOR = "\033[95m"
PATTERN = f"{PATTERN_COLOR}X{RESET}"


def maze_to_ascii(
    grid: list[list[int]],
    entry: tuple[int, int],
    exit_: tuple[int, int],
    path: list[tuple[int, int]] | None = None,
    pattern_cells=None
) -> str:
    H = len(grid)
    W = len(grid[0])

    canvas_rows = 2 * H + 1
    canvas_cols = 4 * W + 1
    canvas = [[' '] * canvas_cols for _ in range(canvas_rows)]

    for gy in range(H + 1):
        for gx in range(W + 1):
            canvas[2 * gy][4 * gx] = f"{WALL}*{RESET}"

    for gy in range(H):
        for gx in range(W):
            if grid[gy][gx] & NORTH:
                for i in range(1, 4):
                    canvas[gy * 2][gx * 4 + i] = f"{WALL}═{RESET}"

    for gy in range(H):
        for gx in range(W):
            if grid[gy][gx] & WEST:
                canvas[gy * 2 + 1][gx * 4] = f"{WALL}║{RESET}"

    for gy in range(H):
        if grid[gy][W - 1] & EAST:
            canvas[2 * gy + 1][4 * W] = f"{WALL}║{RESET}"

    for gx in range(W):
        if grid[H - 1][gx] & SOUTH:
            for i in range(1, 4):
                canvas[2 * H][4 * gx + i] = f"{WALL}═{RESET}"

    pattern_set = set(pattern_cells or [])
    path_set = set(path or [])

    for gy in range(H):
        for gx in range(W):
            if (gx, gy) == entry:
                char = "\033[32m█\033[0m"
            elif (gx, gy) == exit_:
                char = "\033[31m█\033[0m"
            elif (gx, gy) in pattern_set:
                char = PATTERN
            elif (gx, gy) in path_set:
                char = f"{PATH}.{RESET}"
            else:
                char = ' '
            canvas[2 * gy + 1][4 * gx + 2] = char

    return '\n'.join(''.join(row) for row in canvas)
