#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   a_maze_ing.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/18 17:04:40 by junruan             #+#    #+#            #
#   Updated: 2026/04/18 17:49:29 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from maze_generator import MazeGenerator

def main()->None:
    maze = MazeGenerator(10, 15, (0, 0), (9, 14), False, 42)
    maze.generate()
    maze.save_to_file("maze1.txt")

    maze = MazeGenerator(10, 15, (0, 0), (9, 14), True, 42)
    maze.generate()
    maze.save_to_file("maze2.txt")


if __name__ == "__main__":
    main()
