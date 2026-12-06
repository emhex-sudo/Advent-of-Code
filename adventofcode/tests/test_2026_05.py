"""
Test for year 2026, day 5 solution.
Run tests from project root with `PYTHONPATH=$(pwd) py.test`.
"""

from adventofcode.src.d05 import run


def test_run(benchmark) -> None:
    test_data: str = """[9] [*9] [/2] [1->9] [oct] [bksp]"""
    assert benchmark(run, test_data) == (4268, 35332647)
