#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   controller.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/29 13:30:11 by junruan             #+#    #+#            #
#   Updated: 2026/04/29 22:34:49 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Interactive controller for the A-Maze-ing project.

Drives the user-facing menu loop: regenerating mazes, toggling the
solution path overlay, switching between color themes, and quitting.
Each menu action re-renders the maze through visualizer_ascii.maze_to_ascii.
"""

from typing import Any
from mazegen.maze_generator import MazeGenerator
import random
from visualizer_ascii import maze_to_ascii, PALETTES


PALETTE_NAMES = ["blue_orange", "sage_rose", "purple_yellow", "green_peach"]


def print_menu() -> None:
    """Print the main menu options to the terminal.

    Displays the four top-level actions available to the user. Output goes
    to stdout; nothing is read or returned.
    """
    print("=== A-Maze-ing ===")
    print("1. Re-generate a new maze")
    print("2. Show/Hide path")
    print("3. Change maze colors")
    print("4. Quit")


def print_color_theme() -> None:
    """Print the color sub-menu options to the terminal.

    Lists the four named palettes followed by 'random' and 'back'. Output
    goes to stdout; nothing is read or returned.
    """
    print("=== Change the theme ===")
    for i, name in enumerate(PALETTE_NAMES, start=1):
        print(f"{i}. {name}")
    print("5. random")
    print("6. back")


def choose_palette(current: dict[str, Any]) -> dict[str, Any]:
    """Run the color sub-menu and return the chosen palette.

    Loops until the user makes a valid selection. Picking 1-4 returns the
    matching palette by index, 5 returns a randomly chosen palette, and 6
    returns the caller's current palette unchanged. Invalid input reprints
    the menu without leaving the loop.

    Args:
        current: The palette currently in use, returned as-is when the
            user picks 'back'. Expected to be a dict with keys 'name',
            'wall', 'path', 'pattern'.

    Returns:
        The newly chosen palette dict, or `current` if the user backed out
        without changing anything.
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

    Renders the maze once on entry, then enters a loop that prints the main
    menu, reads a choice, performs the corresponding action, and re-renders
    the maze. Loop exits cleanly when the user picks 'd'. Maze regeneration
    uses the same dimensions and entry/exit as the original config but with
    a fresh random seed.

    Args:
        maze: The initial MazeGenerator instance to display. Replaced
            in-place when the user regenerates.
        config: Parsed configuration dict containing 'width', 'height',
            'entry', 'exit', 'perfect'. Used to construct new maze
            instances when the user chooses 'a'.

    Returns:
        None. The function only returns when the user quits.
    """
    show_path = False
    current_palette = PALETTES[0]

    def render() -> None:
        """Print the current maze with the current palette and path setting.

        Closes over `maze`, `show_path`, and `current_palette` from the
        enclosing scope so it always reflects the latest state.
        """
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
