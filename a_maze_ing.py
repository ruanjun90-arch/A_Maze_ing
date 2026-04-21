#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   a_maze_ing.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/18 17:04:40 by junruan             #+#    #+#            #
#   Updated: 2026/04/21 17:17:52 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from maze_generator import MazeGenerator

def main()->None:
    maze = MazeGenerator(20, 15, (0, 0), (19,14), False, 42)
    maze.generate()
    maze.save_to_file("output_maze.txt")


if __name__ == "__main__":
    main()
