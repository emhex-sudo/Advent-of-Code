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
        line_length = len(line)
        encoded = line.encode().replace(b"?", b"\0")
        for length in range(1, line_length + 1):
            path = bytearray(encoded[:length])
            valid = True
            for index in range(length, line_length):
                char = encoded[index]
                if char == 0:
                    continue
                instruction_index = index % length
                if path[instruction_index] == 0:
                    path[instruction_index] = char
                elif path[instruction_index] != char:
                    valid = False
                    break
            if valid:
                total_cost += length
                break
    return total_cost


def part2(data: List[str]) -> int:
    full = ["".join(data)]
    return part1(full)


def run(data: str) -> Solution:
    parsed: List[str] = parse(data)
    return (part1(parsed), part2(parsed))
