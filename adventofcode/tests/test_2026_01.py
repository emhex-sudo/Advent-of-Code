"""
Test for year 2026, day 1 solution.
Run tests from project root with `PYTHONPATH=$(pwd) py.test`.
"""

from adventofcode.src.d01 import run


def test_run(benchmark) -> None:
    test_data = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
  """
    assert benchmark(run, test_data) == (186276, 193050)
