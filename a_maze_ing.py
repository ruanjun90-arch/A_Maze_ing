#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   a_maze_ing.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/18 17:04:40 by junruan             #+#    #+#            #
#   Updated: 2026/05/01 21:55:08 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Command-line entry point for the A-Maze-ing project.

Reads a config file passed as the only argument, generates a maze using
the requested algorithm and parameters, saves the solved maze to disk,
and launches the interactive ASCII viewer. Run as:

    python a_maze_ing.py <config_file>
"""
import sys

from mazegen.config_parser import parse_config
from mazegen import MazeGenerator
from mazegen.writer import save_to_file
from controller import run_menu


def main() -> None:
    """Entry point for the A-Maze-ing CLI.

    Parses the config file path from argv, builds the maze, writes the
    solved maze to disk, and hands control to the interactive menu loop.
    Any OSError or ValueError raised during config parsing or file I/O is
    caught and surfaced as a one-line error message before exiting with
    status 1.

    Args:
        None. Reads the config file path from sys.argv[1].

    Returns:
        None. Exits the process with status 0 on normal quit, or status 1
        on usage error or any caught OSError / ValueError.

    Raises:
        SystemExit: Always raised on error paths (missing argument,
            unreadable config, invalid config values). Not raised on the
            normal exit path; the function simply returns.
    """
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

        try:
            run_menu(maze, config)
        except Exception as exc:
            print(f"Error in interactive mode: {exc}")
            raise SystemExit(1)

    except (OSError, ValueError) as exc:
        print(f"Error: {exc}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
