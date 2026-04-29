#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   a_maze_ing.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/18 17:04:40 by junruan             #+#    #+#            #
#   Updated: 2026/04/29 20:55:16 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys

from mazegen.config_parser import parse_config
from mazegen.maze_generator import MazeGenerator
from mazegen.solver import solve_bfs
from mazegen.writer import save_to_file
from visualizer_ascii import maze_to_ascii
from controller import run_menu


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <config_file>")
        raise SystemExit(1)

    try:
        config = parse_config(sys.argv[1])

        maze = MazeGenerator(
            config["width"],
            config["height"],
            config["entry"],
            config["exit"],
            config["perfect"],
            config["seed"],
        )

        path_str = maze.path_solution()

        save_to_file(
            config["output_file"],
            maze.grid,
            config["entry"],
            config["exit"],
            path_str,
        )

        show_path = True
        path = solve_bfs(maze.grid, config["entry"], config["exit"])

        pattern_cells = maze.sealed
        print(
            maze_to_ascii(
                maze.grid,
                config["entry"],
                config["exit"],
                path if show_path else None,
                pattern_cells=pattern_cells,
                palette=None
            )
        )

        run_menu(maze, config)

    except (OSError, ValueError) as exc:
        print(f"Error: {exc}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
