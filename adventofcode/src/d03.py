"""
Solution for day 3 of the 2026 Advent of Code calendar.
Run it with the command `python -m adventofcode run_solution 3` from the project root.
"""

from typing import Dict, Tuple

from adventofcode.typesAOC import Solution


def parse(data: str) -> Dict[int, Dict[int, str]]:
    grid: Dict[str, tuple[int, int]] = {}
    width = 0
    height = 0
    for y, line in enumerate(data.split()):
        height = max(height, y + 1)
        for x, cell in enumerate(line):
            grid[f"{x} {y}"] = cell
            width = max(width, x + 1)
    return grid, width, height


def find_squares(grid: Dict[str, tuple[int, int]], x: int, y: int) -> int:
    _x = x
    _y = y
    nx = _x + 1
    ny = _y + 1
    squares = 0
    while True:
        key1 = f"{nx} {_y}"
        key2 = f"{_x} {ny}"
        key3 = f"{nx} {ny}"

        c1 = grid.get(key1, None)
        c2 = grid.get(key2, None)
        c3 = grid.get(key3, None)
        if c1 is None or c2 is None or c3 is None:
            break
        if c1 == "#" and c2 == "#" and c3 == "#":
            squares += 1
        nx += 1
        ny += 1
    return squares


def find_squares_rotated(
    grid: Dict[str, tuple[int, int]], width: int, height: int, x: int, y: int
) -> int:
    _x = x
    _y = y
    nx = _x + 1
    ny = _y - 1
    squares = 0
    for y1 in range(_y, height):
        for x1 in range(_x + 1, width):
            if x1 == _x and y1 == _y:
                continue
            key1 = f"{x1} {y1}"
            cell1 = grid.get(key1, None)
            if cell1 != "#":
                continue
            dx = x1 - _x
            dy = _y - y1
            x2 = x1 + dy
            y2 = y1 + dx
            key2 = f"{x2} {y2}"
            cell2 = grid.get(key2, None)
            if cell2 != "#":
                continue
            x3 = x2 - dx
            y3 = y2 + dy
            key3 = f"{x3} {y3}"
            cell3 = grid.get(key3, None)
            if cell3 != "#":
                continue
            squares += 1
    return squares



def part1(grid: Dict[str, tuple[int, int]], width: int, height: int) -> int:
    total_squares = 0
    for y in range(height):
        for x in range(width):
            cell = grid[f"{x} {y}"]
            if cell != "#":
                continue
            total_squares += find_squares(grid, x, y)

    return total_squares


def part2(grid: Dict[str, tuple[int, int]], width: int, height: int) -> int:
    total_squares = 0
    for y in range(height):
        for x in range(width):
            cell = grid[f"{x} {y}"]
            if cell != "#":
                continue
            total_squares += find_squares_rotated(grid, width, height, x, y)

    return total_squares


def run(data: str) -> Solution:
    parsed_data: Tuple[Dict[str, Tuple[int, int]], int, int] = parse(data)
    return (part1(*parsed_data), part2(*parsed_data))
