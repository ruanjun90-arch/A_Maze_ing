#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   controller.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/29 13:30:11 by junruan             #+#    #+#            #
#   Updated: 2026/04/29 21:41:38 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from typing import Any
from mazegen.maze_generator import MazeGenerator
import random
from visualizer_ascii import maze_to_ascii, PALETTES


PALETTE_NAMES = ["blue_orange", "sage_rose", "purple_yellow", "green_peach"]

def print_menu() -> None:
    """Print the interactive menu options to the terminal."""
    print("=== A-Maze-ing ===")
    print("1. Re-generate a new maze")
    print("2. Show/Hide path")
    print("3. Change maze colors")
    print("4. Quit")


def print_color_theme() -> None:
    """Print the interactive menu options for colors."""
    print("=== Change the theme ===")
    for i, name in enumerate(PALETTE_NAMES, start=1):
        print(f"{i}. {name}")
    print("5. random")
    print("6. back")


def choose_palette(current: dict[str, Any]) -> dict[str, Any]:
    """Run the color sub-menu and return the chosen palette.

    Args:
        current: The palette currently in use, returned unchanged
            if the user picks 'back'.

    Returns:
        The newly chosen palette, or `current` if the user backed out.
    """
    while True:
        print_color_theme()
        option = input("Choice? (1-6): ")

        if option in ("1", "2", "3", "4"):
            chosen = PALETTES[int(option) - 1]
            print(f"Theme changed to: {PALETTE_NAMES[int(option) - 1]}")
            return chosen
        elif option == "5":
            i = random.randrange(len(PALETTES))
            print(f"Theme changed to: {PALETTE_NAMES[i]} (random)")
            return PALETTES[i]
        elif option == "6":
            return current
        else:
            print("Invalid choice, try again.")


def run_menu(maze: MazeGenerator, config: dict[str, Any]) -> None:
    """Run the interactive menu loop until the user quits.

    Args:
        maze: The initial maze to display and operate on.
        config: The parsed configuration dict (used for re-generation).
    """
    show_path = False
    current_palette = PALETTES[0]

    def render() -> None:
        path = maze.path if show_path else None
        print(maze_to_ascii(
            maze.grid,
            maze.entry,
            maze.exit_,
            path=path,
            pattern_cells=maze.sealed,
            palette=current_palette,
        ))

    render()

    while True:
        print_menu()
        choice = input("Choice? (1-4): ")

        if choice == "1":
            maze = MazeGenerator(
                config["width"],
                config["height"],
                config["entry"],
                config["exit"],
                config["perfect"],
                None,
            )
            print("New maze generated!")
        elif choice == "2":
            show_path = not show_path
            print(f"Path display: {'ON' if show_path else 'OFF'}")
        elif choice == "3":
            current_palette = choose_palette(current_palette)
        elif choice == "4":
            print(f"You chose option {choice}.\nGoodbye!")
            break
        else:
            print("Invalid choice, try again.")
            continue

        render()
