#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   constants.py                                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/26 15:58:26 by junruan             #+#    #+#            #
#   Updated: 2026/04/30 10:48:54 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Wall direction constants and movement vectors used across the project.

Walls are encoded as a bitmask: each direction is a distinct power of
two so a cell can hold any combination of closed walls in a single int
(see ALL_WALLS). DX/DY map a direction to its (x, y) movement delta;
OPPOSITE pairs each direction with the wall it shares with its neighbor.
"""


NORTH: int = 1
EAST: int = 2
SOUTH: int = 4
WEST: int = 8
ALL_WALLS: int = NORTH | EAST | SOUTH | WEST

DX: dict[int, int] = {NORTH: 0, EAST: 1, SOUTH: 0, WEST: -1}
DY: dict[int, int] = {NORTH: -1, EAST: 0, SOUTH: 1, WEST: 0}
DIRECTIONS: list[int] = [NORTH, EAST, SOUTH, WEST]
OPPOSITE: dict[int, int] = {
    NORTH: SOUTH,
    EAST: WEST,
    SOUTH: NORTH,
    WEST: EAST
}
