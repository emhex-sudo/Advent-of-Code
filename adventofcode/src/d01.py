"""
Solution for day 1 of the 2026 Advent of Code calendar.
Run it with the command `python -m adventofcode run_solution 1` from the project root.
"""

from adventofcode.typesAOC import Solution
from collections import Counter


def get_occurences(data: list[int]) -> Counter:
    occurences = Counter(data)
    return occurences


def part_1(data: list[int]) -> int:
    occurences = get_occurences(data)
    most_common = occurences.most_common(3)
    return most_common[0][0] * most_common[1][0] * most_common[2][0]

def part_2(data: list[int]) -> int:
    occurences = get_occurences(data)
    least_common = occurences.most_common()[:-4:-1]
    return least_common[0][0] * least_common[1][0] * least_common[2][0]

def run(data: str) -> Solution:
    # not yet implemented!
    parsed_data = [int(x) for x in data.splitlines() if x.strip()]
    part1 = part_1(parsed_data)
    part2 = part_2(parsed_data)
    return (part1, part2)
