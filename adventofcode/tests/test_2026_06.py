"""
Test for year 2026, day 6 solution.
Run tests from project root with `PYTHONPATH=$(pwd) py.test`.
"""

from adventofcode.src.d06 import run


def test_run(benchmark) -> None:
    test_data: str = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
    assert benchmark(run, test_data, True) == (6, (12,22))
