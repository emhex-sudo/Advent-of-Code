"""
Test for year 2026, day 2 solution.
Run tests from project root with `PYTHONPATH=$(pwd) py.test`.
"""

from adventofcode.src.d02 import run


def test_1(benchmark) -> None:
    test_part_1: str = "roygbv"
    assert benchmark(run, test_part_1)[0] == 11


def test_2(benchmark) -> None:
    test_part_1: str = "vbgyor"
    assert benchmark(run, test_part_1)[0] == 30


def test_3(benchmark) -> None:
    test_part_1: str = "vvvvvv"
    assert benchmark(run, test_part_1)[0] == 35


def test_4(benchmark) -> None:
    test_part_2: str = "vrvbvg"
    assert benchmark(run, test_part_2)[1] == 33


def test_5(benchmark) -> None:
    test_part_2: str = "groovyyoyo"
    assert benchmark(run, test_part_2)[1] == 55


def test_6(benchmark) -> None:
    test_part_2: str = "roygbvroygbvroygbv"
    assert benchmark(run, test_part_2)[1] == 103
