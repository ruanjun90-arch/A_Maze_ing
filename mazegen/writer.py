#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   writer.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/26 16:20:47 by junruan             #+#    #+#            #
#   Updated: 2026/04/26 17:10:20 by junruan            ###   ########.fr      #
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

    The output format consists of a sequence of hex-encoded rows
    (one per line), a blank line, the entry coordinates, the exit
    coordinates, and finally the solution string on its own line.

    Args:
        filename (str): Path to the file to write.
        grid (list[list[int]]): 2D grid of wall bitmasks (height x width).
        entry (tuple[int, int]): Entry cell as (x, y).
        exit_ (tuple[int, int]): Exit cell as (x, y).
        solution (str): Solution directions string (e.g. "NESW...").

    Returns:
        None: The function writes to disk and returns nothing.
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
