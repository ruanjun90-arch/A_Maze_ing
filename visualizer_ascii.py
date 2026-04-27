#!/usr/bin/env python3

# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   visualizer_ascii.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/27 08:50:23 by juruan              #+#    #+#            #
#   Updated: 2026/04/27 13:42:04 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from mazegen.constants import NORTH, WEST


def maze_to_ascii(grid: list[list[int]]) -> str:
    """把迷宫 grid 转成 ASCII 字符串。"""
    H = len(grid)
    W = len(grid[0])

    # 创建画布
    canvas_rows = 2 * H + 1
    canvas_cols = 4 * W + 1
    canvas = [[' '] * canvas_cols for _ in range(canvas_rows)]

    # === 循环 1: 画所有交叉点 (+) ===
    for gy in range(0, H + 1):
        for gx in range(0, W + 1):
            canvas[2 * gy][4 * gx] = '+'

    # === 循环 2: 画所有水平墙 (---) ===
    for gy in range(1, H + 1):
        for gx in range(1, W + 1):
            if grid[gy][gx] & NORTH:
                for i in range(1, 4):
                    canvas[gy * 2][gx * 4 + i] = '-'

    # === 循环 3: 画所有竖墙 (|) ===
    for gy in range(1, canvas_rows):
        for gx in range(1, canvas_cols):
            if grid[gy][gx] & WEST:
                canvas[gy * 2 + 1][gx * 4] = '|'

    return '\n'.join(''.join(row) for row in canvas)

if 
