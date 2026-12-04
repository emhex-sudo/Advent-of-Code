"""
Solution for day 3 of the 2026 Advent of Code calendar.
Run it with the command `python -m adventofcode run_solution 3` from the project root.
"""

from bisect import bisect_right, bisect_left
from typing import List, Tuple

from adventofcode.typesAOC import Solution


def parse(data: str) -> Tuple[List[str], int, int]:
    grid = data.split()
    return grid, len(grid[0]), len(grid)


def preprocess(grid: list[str], width: int, height: int):
    rows = [0] * height
    columns = [0] * width
    diagonals = [0] * (width + height - 1)
    points = [[] for _ in range(height)]

    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell == "#":
                rows[y] |= 1 << x
                columns[x] |= 1 << y
                diagonals[x - y + height - 1] |= 1 << y
                points[y].append(x)

    return rows, columns, diagonals, points


def part1(rows: list[int], width: int, height: int) -> int:
    total = 0

    for y in range(height - 1):
        a = rows[y]
        max_d = min(width - 1, height - y - 1)

        for d in range(1, max_d + 1):
            b = rows[y + d]
            total += (a & (a >> d) & b & (b >> d)).bit_count()

    return total


def part2(
    rows: list[int],
    columns: list[int],
    diagonals: list[int],
    points: list[list[int]],
    width: int,
    height: int,
) -> int:
    occupied_rows = [y for y, xs in enumerate(points) if xs]
    total = 0

    for y, xs in enumerate(points):
        if not xs:
            continue

        start = bisect_left(occupied_rows, y)
        max_y = height - y - 1

        for x in xs:
            max_dy = x if x < max_y else max_y
            end = bisect_right(occupied_rows, y + max_dy)
            max_dx = width - x - 1

            for i in range(start, end):
                y1 = occupied_rows[i]
                dy = y1 - y

                limit = height - y1 - 1
                if max_dx < limit:
                    limit = max_dx

                if limit <= 0:
                    continue

                candidates = rows[y1] >> (x + 1)
                if not candidates:
                    continue

                candidates &= columns[x - dy] >> (y + 1)
                if not candidates:
                    continue

                candidates &= diagonals[x - y - 2 * dy + height - 1] >> (y1 + 1)

                if candidates:
                    total += (candidates & ((1 << limit) - 1)).bit_count()

    return total


def run(data: str) -> Solution:
    grid, width, height = parse(data)

    rows, columns, diagonals, points = preprocess(grid, width, height)

    return (
        part1(rows, width, height),
        part2(rows, columns, diagonals, points, width, height),
    )
