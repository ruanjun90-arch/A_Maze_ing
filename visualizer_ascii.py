#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   visualizer_ascii.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/27 08:50:23 by juruan              #+#    #+#            #
#   Updated: 2026/04/27 18:42:12 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from mazegen.constants import NORTH, WEST, EAST, SOUTH, ALL_WALLS


def maze_to_ascii(
    grid: list[list[int]],
    entry: tuple[int, int],
    exit_: tuple[int, int],
    path: list[tuple[int, int]] | None = None,
) -> str:
    H = len(grid)
    W = len(grid[0])

    canvas_rows = 2 * H + 1
    canvas_cols = 4 * W + 1
    canvas = [[' '] * canvas_cols for _ in range(canvas_rows)]

    for gy in range(H + 1):
        for gx in range(W + 1):
            canvas[2 * gy][4 * gx] = '+'

    for gy in range(H):
        for gx in range(W):
            if grid[gy][gx] & NORTH:
                for i in range(1, 4):
                    canvas[gy * 2][gx * 4 + i] = '-'

    for gy in range(H):
        for gx in range(W):
            if grid[gy][gx] & WEST:
                canvas[gy * 2 + 1][gx * 4] = '|'

    for gy in range(H):
        if grid[gy][W - 1] & EAST:
            canvas[2 * gy + 1][4 * W] = '|'

    for gx in range(W):
        if grid[H - 1][gx] & SOUTH:
            for i in range(1, 4):
                canvas[2 * H][4 * gx + i] = '-'

    path_set = set(path or [])

    for gy in range(H):
        for gx in range(W):
            if (gx, gy) == entry:
                char = 'S'
            elif (gx, gy) == exit_:
                char = 'E'
            elif (gx, gy) in path_set:
                char = '.'
            else:
                char = ' '
            canvas[2 * gy + 1][4 * gx + 2] = char

    return '\n'.join(''.join(row) for row in canvas)
