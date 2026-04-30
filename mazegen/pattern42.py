#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   pattern42.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/19 08:57:19 by junruan             #+#    #+#            #
#   Updated: 2026/04/19 09:36:05 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Generate the '42' logo pattern as sealed maze cells.

Defines two ASCII templates (FOUR and TWO) representing the digits '4'
and '2', and computes which maze cells should be sealed (left as walls)
to render the logo centered inside the maze. Used by the maze generator
when the user requests a non-perfect maze with the 42 pattern.
"""


FOUR = [
     "X..",
     "X..",
     "XXX",
     "..X",
     "..X",
]

TWO = [
    "XXX",
    "..X",
    "XXX",
    "X..",
    "XXX",
]

SPACING = 1

PATTERN_HEIGHT = len(FOUR)
PATTERN_WIDTH = len(FOUR[0]) + SPACING + len(TWO[0])


def get_42_cells(maze_width: int, maze_height: int) -> set[tuple[int, int]]:
    """Return the global coordinates of cells forming a centered '42' logo.

    Computes the (x, y) positions inside the maze where cells should be
    sealed (kept as walls) to display the '42' pattern. The pattern is
    centered using integer division, so any extra space biases toward
    the top-left.

    Assumes FOUR and TWO have equal height; only FOUR's height is used
    to compute PATTERN_HEIGHT.

    Args:
        maze_width: Width of the maze in cells. Must be >= PATTERN_WIDTH.
        maze_height: Height of the maze in cells. Must be >= PATTERN_HEIGHT.

    Returns:
        Set of (x, y) tuples in maze-global coordinates (not pattern-local).
        Returns the minimal set of cells where the ASCII templates have 'X'.

    Raises:
        ValueError: If the maze is strictly smaller than the pattern in
            either dimension. Equality (exact fit, no padding) is allowed.
    """
    if maze_width < PATTERN_WIDTH or maze_height < PATTERN_HEIGHT:
        raise ValueError("Maze too small to contain '42' pattern")

    start_x = (maze_width - PATTERN_WIDTH) // 2
    start_y = (maze_height - PATTERN_HEIGHT) // 2
    sealed: set[tuple[int, int]] = set()

    for dy, row in enumerate(FOUR):
        for dx, cell in enumerate(row):
            if cell == "X":
                sealed.add((start_x + dx, start_y + dy))

    two_start_x = start_x + len(FOUR[0]) + SPACING
    for dy, row in enumerate(TWO):
        for dx, cell in enumerate(row):
            if cell == "X":
                sealed.add((two_start_x + dx, start_y + dy))
    return sealed
