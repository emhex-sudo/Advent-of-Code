"""
Solution for day 2 of the 2026 Advent of Code calendar.
Run it with the command `python -m adventofcode run_solution 2` from the project root.
"""

from collections import Counter
from adventofcode.typesAOC import Solution

PATH: str = "roygbv"
PATH_PART_2: str = "r" + PATH[:0:-1]
PATH_LEN: int = len(PATH)
POSITIONS = {c: i for i, c in enumerate(PATH)}


def part_1(data: list[str]) -> int:
    """Solve part 1 for day 2.

    Args:
        data (list[str]): Parsed input.

    Returns:
        int: Amount of steps taken.
    """
    ptr: int = 0
    for c in data:
        while PATH[(ptr := ptr + 1) % PATH_LEN] != c:
            pass
    return ptr


def part_2(data: list[str]) -> int:
    """Solve part 2 for day 2.

    Args:
        data (list[str]): Parsed input.

    Returns:
        int: Amount of steps taken after optimizing data order.
    """
    counts: Counter[str] = Counter(data)
    ptr: int = 0

    for c in PATH_PART_2:
        count: int = counts[c]
        if count:
            steps: int = (POSITIONS[c] - ptr) % PATH_LEN or PATH_LEN
            ptr += steps + (count - 1) * PATH_LEN

    return ptr


def run(data: str) -> Solution:
    """Orchastrator

    Args:
        data (str): Unparsed data

    Returns:
        Solution: Solution for the 2 parts
    """
    parsed_data: list[str] = list(data.strip())
    return (part_1(parsed_data), part_2(parsed_data))
