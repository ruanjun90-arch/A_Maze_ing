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
    """
    Return the coordinates of the centered sealed cells forming the '42'.

    Raises:
        ValueError: If the maze is too small to contain the pattern.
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
