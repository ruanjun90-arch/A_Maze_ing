#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   writer.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/26 16:20:47 by junruan             #+#    #+#            #
#   Updated: 2026/04/29 23:02:46 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def save_to_file(
    filename: str,
    grid: list[list[int]],
    entry: tuple[int, int],
    exit_: tuple[int, int],
    solution: str,
) -> None:
    """Write the maze output file in the project's expected format.

    The file layout is:
        - One line per grid row, each cell as an uppercase hex digit
          with no separator.
        - A blank line.
        - Entry coordinates on their own line as "x,y".
        - Exit coordinates on their own line as "x,y".
        - Solution string on its own line.

    Args:
        filename: Path to the output file. Overwrites if it exists.
        grid: 2D grid of wall bitmasks indexed as grid[y][x].
        entry: Entry cell as (x, y).
        exit_: Exit cell as (x, y). Trailing underscore avoids
            shadowing the built-in exit().
        solution: Direction string composed of N/E/S/W characters,
            one per step from entry to exit.

    Returns:
        None. The function's effect is the file written to disk.

    Raises:
        OSError: If the file cannot be opened or written.
    """

    with open(filename, "w") as f:
        for row in grid:
            row_str = "".join(format(cell, "X") for cell in row)
            f.write(f"{row_str}\n")

        f.write("\n")

        entry_x, entry_y = entry
        f.write(f"{entry_x},{entry_y}\n")

        exit_x, exit_y = exit_
        f.write(f"{exit_x},{exit_y}\n")

        f.write(f"{solution}\n")
