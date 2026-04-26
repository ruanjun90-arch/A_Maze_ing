#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   a_maze_ing.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: yoantoin <yoantoin@student.42luxembourg.lu   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/18 17:04:40 by junruan             #+#    #+#            #
#   Updated: 2026/04/26 23:07:59 by yoantoin           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys

from mazegen.config_parser import parse_config
from mazegen.maze_generator import MazeGenerator
from mazegen.writer import save_to_file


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
            config.get("seed", 42),
        )
        save_to_file(
            config["output_file"],
            maze.grid,
            config["entry"],
            config["exit"],
            maze.path_solution(),
        )
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
