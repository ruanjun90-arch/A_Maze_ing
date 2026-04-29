#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   visualizer_ascii.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/27 08:50:23 by juruan              #+#    #+#            #
#   Updated: 2026/04/29 22:24:46 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""ASCII renderer for the A-Maze-ing project.

Turns a generated maze grid into a colorized ASCII string suitable for
printing to a true-color terminal. Each logical cell becomes a 4x2 block
in the output canvas, with walls drawn between cells. Entry and exit are
marked with hearts, the solution path with dots, and sealed (pattern)
cells with X markers. Colors are configurable through the PALETTES list.
"""

from mazegen.constants import NORTH, WEST, EAST, SOUTH
from typing import Any, cast


def rgb(r: int, g: int, b: int, text: str) -> str:
    """Wrap a string with ANSI 24-bit color escape codes.

    Builds an escape sequence so the given text appears in the specified RGB
    color when printed to a true-color terminal. The reset code is appended
    so subsequent output is uncolored.

    Args:
        r: Red channel intensity (0-255).
        g: Green channel intensity (0-255).
        b: Blue channel intensity (0-255).
        text: The text to be colorized. Not modified, only wrapped.

    Returns:
        The original text wrapped with ANSI escape codes, ready to be passed to
        print()
    """
    return f"\033[38;2;{r};{g};{b}m{text}\033[0m"


PALETTES = [
    {
        "name": "blue_orange",
        "wall": (196, 154, 108),
        "path": (108, 122, 137),
        "pattern": (220, 210, 190),
    },
    {
        "name": "sage_rose",
        "wall": (176, 122, 122),
        "path": (122, 143, 122),
        "pattern": (230, 215, 205),
    },
    {
        "name": "purple_yellow",
        "wall": (134, 123, 145),
        "path": (180, 155, 120),
        "pattern": (225, 220, 190),
    },
    {
        "name": "green_peach",
        "wall": (111, 143, 139),
        "path": (196, 138, 122),
        "pattern": (230, 210, 195),
    }
]


def maze_to_ascii(
    grid: list[list[int]],
    entry: tuple[int, int],
    exit_: tuple[int, int],
    path: list[tuple[int, int]] | None = None,
    pattern_cells: set[tuple[int, int]] | None = None,
    palette: dict[str, Any] | None = None,
) -> str:
    """Render a maze grid as a colorized ASCII string.

    Each logical cell is expanded to a 4-column by 2-row block on the output
    canvas, allowing walls (drawn with '=' and '║') and corners ('*') to sit
    between cells without overlapping. Entry and exit are marked with colored
    heart glyphs; the solution path (if provided) uses '.' and sealed cells
    use 'X'. Colors are emitted as ANSI 24-bit escape codes via rgb().

    Args:
        grid: 2D list indexed as grid[y][x] where each int is a bitmask of
            wall flags built from NORTH | WEST | EAST | SOUTH. A set bit
            means the wall on that side of the cell is closed.
        entry: Coordinates of the entry cell as (x, y). Drawn as a green
            heart on the canvas.
        exit_: Coordinates of the exit cell as (x, y). Drawn as a red heart.
            The trailing underscore avoids shadowing Python's built-in exit.
        path: Optional list of (x, y) coordinates forming the solution path
            from entry to exit. If None, no path is drawn.
        pattern_cells: Optional set of (x, y) coordinates marking sealed
            cells (cells closed off from traversal). Drawn as 'X'.
        palette: Optional dict with keys 'wall', 'path', 'pattern', each
            mapping to a (r, g, b) tuple. Defaults to PALETTES[0] when None.

    Returns:
        A multi-line string with embedded ANSI escape codes, ready to be
        printed. Renders correctly only in terminals supporting 24-bit
        truecolor; in other terminals the escape sequences may show as
        literal characters.
    """
    H = len(grid)
    W = len(grid[0])

    if palette is None:
        palette = PALETTES[0]

    wall = cast(tuple[int, int, int], palette["wall"])
    path_color = cast(tuple[int, int, int], palette["path"])
    pattern_color = cast(tuple[int, int, int], palette["pattern"])

    canvas_rows = 2 * H + 1
    canvas_cols = 4 * W + 1
    canvas = [[' '] * canvas_cols for _ in range(canvas_rows)]

    for gy in range(H + 1):
        for gx in range(W + 1):
            canvas[2 * gy][4 * gx] = rgb(*wall, "*")

    for gy in range(H):
        for gx in range(W):
            if grid[gy][gx] & NORTH:
                for i in range(1, 4):
                    canvas[gy * 2][gx * 4 + i] = rgb(*wall, "=")

    for gy in range(H):
        for gx in range(W):
            if grid[gy][gx] & WEST:
                canvas[gy * 2 + 1][gx * 4] = rgb(*wall, "║")

    for gy in range(H):
        if grid[gy][W - 1] & EAST:
            canvas[2 * gy + 1][4 * W] = rgb(*wall, "║")

    for gx in range(W):
        if grid[H - 1][gx] & SOUTH:
            for i in range(1, 4):
                canvas[2 * H][4 * gx + i] = rgb(*wall, "=")

    pattern_set = set(pattern_cells or [])
    path_set = set(path or [])

    for gy in range(H):
        for gx in range(W):
            if (gx, gy) == entry:
                char = rgb(90, 140, 90, "♥")
            elif (gx, gy) == exit_:
                char = rgb(170, 80, 80, "♥")
            elif (gx, gy) in pattern_set:
                char = rgb(*pattern_color, "X")
            elif (gx, gy) in path_set:
                char = rgb(*path_color, ".")
            else:
                char = ' '
            canvas[2 * gy + 1][4 * gx + 2] = char

    return '\n'.join(''.join(row) for row in canvas)
