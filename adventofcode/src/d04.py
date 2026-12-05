"""
Solution for day 4 of the 2026 Advent of Code calendar.
Run it with the command `python -m adventofcode run_solution 4` from the project root.
"""

from typing import List
from adventofcode.typesAOC import Solution


def parse(data: str) -> List[str]:
    return [line for line in data.splitlines()]


def part1(data: List[str]) -> int:
    total_cost: int = 0
    for line in data:
        for length in range(1, len(line) + 1):
            path: List[None|str] = [None] * length
            valid: bool = True
            for index, char in enumerate(line):
                instruction_index = index % length
                if char == "?":
                    continue

                if path[instruction_index] is None:
                    # Store the color
                    path[instruction_index] = char

                elif path[instruction_index] != char:
                    # Candidate pattern is invalid
                    valid = False
                    break
            if valid:
                total_cost += len(path)
                break
    return total_cost


def part2(data: List[str]) -> int:
    full = ["".join(data)]
    return part1(full)


def run(data: str) -> Solution:
    parsed: List[str] = parse(data)
    return (part1(parsed), part2(parsed))
