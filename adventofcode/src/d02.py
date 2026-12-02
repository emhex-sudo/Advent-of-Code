"""
Solution for day 2 of the 2026 Advent of Code calendar.
Run it with the command `python -m adventofcode run_solution 2` from the project root.
"""

from adventofcode.typesAOC import Solution

PATH: str = "roygbv"


def part_1(data: list[str]) -> int:
    ptr: int = 0
    for i, c in enumerate(data):
        while True:
            ptr += 1
            on = PATH[ptr % len(PATH)]
            if on == c:
                break
    return ptr


def part_2(data: list[str]) -> int:
    optimized_path: str = "".join([c * data.count(c) for c in "r" + PATH[len(PATH):0:-1]])
    return part_1(list(optimized_path))

def run(data: str) -> Solution:
    parsed_data: list[str] = list(data.strip())
    return (part_1(parsed_data), part_2(parsed_data))
