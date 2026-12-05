"""
Test for year 2026, day 4 solution.
Run tests from project root with `PYTHONPATH=$(pwd) py.test`.
"""

from adventofcode.src.d04 import run


def test_run(benchmark) -> None:
    test_data: str = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""
    assert benchmark(run, test_data) == (16, None)
