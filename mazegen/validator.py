#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   validator.py                                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/26 16:32:34 by junruan             #+#    #+#            #
#   Updated: 2026/04/30 10:28:37 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from mazegen.constants import EAST, SOUTH


def has_3x3_open_area(grid: list[list[int]]) -> bool:
    """Check whether the maze contains a fully open 3x3 region.

    A 3x3 region is "fully open" when every internal wall between its
    9 cells is missing. The 42 project rules forbid such regions to
    keep mazes visually structured.

    The check only inspects EAST and SOUTH walls of each cell, since
    every internal wall is shared by two cells (one cell's EAST is
    its right neighbor's WEST). This avoids double-checking. The
    bottom row and rightmost column of the 3x3 block contribute no
    internal walls in their EAST/SOUTH directions, so dx and dy are
    capped at 2 in the corresponding checks.

    Args:
        grid: 2D grid of wall bitmasks indexed as grid[y][x]. Each
            bit indicates a closed wall on that side.

    Returns:
        True if any 3x3 fully open region exists, False otherwise.
        Returns False for grids smaller than 3x3.
    """
    height = len(grid)
    width = len(grid[0]) if height > 0 else 0

    for y in range(height - 2):
        for x in range(width - 2):
            all_open = True

            for dy in range(3):
                for dx in range(3):
                    cell_x = x + dx
                    cell_y = y + dy

                    if dx < 2 and grid[cell_y][cell_x] & EAST:
                        all_open = False
                        break

                    if dy < 2 and grid[cell_y][cell_x] & SOUTH:
                        all_open = False
                        break

                if not all_open:
                    break

            if all_open:
                return True

    return False
