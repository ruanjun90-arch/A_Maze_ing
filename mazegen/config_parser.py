#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   config_parser.py                                     :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: junruan <junruan@student.42.fr>              +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/26 17:31:44 by yoantoin            #+#    #+#            #
#   Updated: 2026/05/02 18:07:39 by junruan            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from __future__ import annotations
from typing import Any


def _parse_bool(value: str) -> bool:
    """Parse a string value into a boolean.

    Accepts various representations of true/false: 'true', '1', 'yes', 'y',
    'on' for True; 'false', '0', 'no', 'n', 'off' for False. Case-insensitive.

    Args:
        value: String representation of a boolean value.

    Returns:
        True if value is a truthy representation, False if falsy.

    Raises:
        ValueError: If the value is not a recognized boolean representation.
    """
    normalized = value.strip().lower()
    if normalized in {"true", "1", "yes", "y", "on"}:
        return True
    if normalized in {"false", "0", "no", "n", "off"}:
        return False
    raise ValueError(f"invalid boolean value: {value!r}")


def _parse_point(value: str, key: str) -> tuple[int, int]:
    """Parse a string coordinate value into a tuple of integers.

    Expected format is 'x,y' where x and y are non-negative integers.

    Args:
        value: String in the form 'x,y' representing coordinates.
        key: Name of the config key being parsed (used in error messages).

    Returns:
        Tuple of (x, y) as non-negative integers.

    Raises:
        ValueError: If the format is invalid, coordinates are not integers,
            or coordinates are negative.
    """
    parts = [part.strip() for part in value.split(",")]
    if len(parts) != 2 or not parts[0] or not parts[1]:
        raise ValueError(f"{key} must be in the form x,y")

    try:
        x = int(parts[0])
        y = int(parts[1])
    except ValueError as exc:
        raise ValueError(f"{key} must contain two integers") from exc
    if x < 0 or y < 0:
        raise ValueError(f"{key} coordinates must be positive integers")

    return x, y


def parse_config(path: str) -> dict[str, Any]:
    """Read and validate a maze configuration file.

    Parses a configuration file in KEY=VALUE format with optional comments
    (lines starting with '#'). Validates all required keys and their values
    according to maze constraints (dimensions, coordinates, etc.).

    Args:
        path: File path to the configuration file.

    Returns:
        Dictionary containing validated config values with keys:
            - width (int): Maze width in cells, > 0
            - height (int): Maze height in cells, > 0
            - entry (tuple[int, int]): Entry point coordinates (x, y)
            - exit (tuple[int, int]): Exit point coordinates (x, y)
            - output_file (str): Path where maze output will be written
            - perfect (bool): Whether to generate a perfect maze
            - seed (int | None): Random seed for reproducibility (optional)

    Raises:
        FileNotFoundError: If the configuration file does not exist.
        ValueError: If the file format is invalid, required keys are missing,
            values fail validation, or constraints are violated.
    """

    raw_values: dict[str, str] = {}
    allowed_keys = {
        "WIDTH",
        "HEIGHT",
        "ENTRY",
        "EXIT",
        "OUTPUT_FILE",
        "PERFECT",
        "SEED",
    }

    with open(path, "r", encoding="utf-8") as file:
        for line_number, raw_line in enumerate(file, start=1):
            line = raw_line.strip()

            if not line or line.startswith("#"):
                continue

            if "=" not in line:
                raise ValueError(f"line {line_number}: expected KEY=VALUE")

            key, value = line.split("=", 1)
            key = key.strip().upper()
            value = value.strip()

            if key not in allowed_keys:
                raise ValueError(
                    f"Error: line {line_number}: unknown key {key!r}"
                )
            if not value:
                raise ValueError(
                    f"Error: line {line_number}: {key} cannot be empty"
                )
            if key in raw_values:
                raise ValueError(
                    f"Error: line {line_number}: duplicate key {key!r}"
                )

            raw_values[key] = value

    required_keys = {
        "WIDTH",
        "HEIGHT",
        "ENTRY",
        "EXIT",
        "OUTPUT_FILE",
        "PERFECT",
    }
    missing = sorted(required_keys - raw_values.keys())
    if missing:
        raise ValueError(
            f"Error: missing required config keys: {', '.join(missing)}"
        )

    try:
        width = int(raw_values["WIDTH"])
    except ValueError as exc:
        raise ValueError("Error: WIDTH must be an integer") from exc
    if width <= 0:
        raise ValueError("Error: WIDTH must be greater than 0")

    try:
        height = int(raw_values["HEIGHT"])
    except ValueError as exc:
        raise ValueError("Error: HEIGHT must be an integer") from exc
    if height <= 0:
        raise ValueError("Error: HEIGHT must be greater than 0")

    entry = _parse_point(raw_values["ENTRY"], "ENTRY")
    exit_ = _parse_point(raw_values["EXIT"], "EXIT")

    if not (0 <= entry[0] < width and 0 <= entry[1] < height):
        raise ValueError("Error: ENTRY must be inside the maze bounds")
    if not (0 <= exit_[0] < width and 0 <= exit_[1] < height):
        raise ValueError("Error: EXIT must be inside the maze bounds")
    if entry == exit_:
        raise ValueError("Error: ENTRY and EXIT must be different")

    output_file = raw_values["OUTPUT_FILE"]
    perfect = _parse_bool(raw_values["PERFECT"])

    config: dict[str, Any] = {
        "width": width,
        "height": height,
        "entry": entry,
        "exit": exit_,
        "output_file": output_file,
        "perfect": perfect,
    }

    if "SEED" in raw_values:
        try:
            config["seed"] = int(raw_values["SEED"])
        except ValueError as exc:
            raise ValueError("Error: SEED must be an integer") from exc
    else:
        config["seed"] = None

    return config
