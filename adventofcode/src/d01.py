"""
Solution for day 1 of the 2026 Advent of Code calendar.
Run it with the command `python -m adventofcode run_solution 1` from the project root.
"""

from collections import Counter
from math import prod
from heapq import nsmallest
from operator import itemgetter
from adventofcode.typesAOC import Solution


def part_1(data: Counter) -> int:
    """Solve part 1 for day 1

    Args:
        data (Counter): Parsed data to process

    Returns:
        int: Product of 3 most common values
    """
    most_common: list[tuple[int, int]] = data.most_common(3)
    return prod(x[0] for x in most_common)


def part_2(data: Counter) -> int:
    """Solve part 2 for day 1

    Args:
        data (Counter): Parsed data to process

    Returns:
        int: Product of the 3 least common items
    """
    least_common: list[tuple[int, int]] = nsmallest(
        3, reversed(data.items()), key=itemgetter(1)
    )
    return prod(value for value, _ in least_common)


def run(data: str) -> Solution:
    """Orchastrator

    Args:
        data (str): Unparsed data

    Returns:
        Solution: Solution for the 2 parts
    """
    parsed_data: Counter = Counter(map(int, data.split()))
    part1: int = part_1(parsed_data)
    part2: int = part_2(parsed_data)
    return part1, part2
