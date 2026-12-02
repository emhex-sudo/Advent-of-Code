"""
Test for year 2026, day 2 solution.
Run tests from project root with `PYTHONPATH=$(pwd) py.test`.
"""

from adventofcode.src.d02 import run


def test_roygbv(benchmark) -> None:
    test_data: str = "roygbv"
    assert benchmark(run, test_data) == (11, None)


def test_vbgyor(benchmark) -> None:
    test_data: str = "vbgyor"
    assert benchmark(run, test_data) == (30, None)


def test_vvvvvv(benchmark) -> None:
    test_data: str = "vvvvvv"
    assert benchmark(run, test_data) == (35, None)
