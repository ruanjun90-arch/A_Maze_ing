#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   validator.py                                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/26 16:32:34 by junruan             #+#    #+#            #
#   Updated: 2026/04/26 16:59:38 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from mazegen.constants import EAST, SOUTH


def has_3x3_open_area(grid: list[list[int]]) -> bool:
    """Detect a forbidden 3x3 open area in the maze grid.

    A forbidden 3x3 open area is a 3x3 block of cells where shared
    walls between neighboring cells are open in both cells, producing
    a fully open 3x3 region.

    Args:
        grid (list[list[int]]): 2D grid of wall bitmasks (height x width).

    Returns:
        bool: True if a forbidden 3x3 open area exists, False otherwise.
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
