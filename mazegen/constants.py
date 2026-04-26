#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   constants.py                                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/26 15:58:26 by junruan             #+#    #+#            #
#   Updated: 2026/04/26 16:05:17 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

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
