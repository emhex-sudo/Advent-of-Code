"""
Test for year 2026, day 3 solution.
Run tests from project root with `PYTHONPATH=$(pwd) py.test`.
"""

from adventofcode.src.d03 import run


def test_1(benchmark) -> None:
    test_data: str = """#...#
.....
.....
.....
#...#"""
    assert benchmark(run, test_data)[0] == 1


def test_2(benchmark) -> None:
    test_data: str = """.#..#
.....
.....
.#..#
....."""
    assert benchmark(run, test_data)[0] == 1


def test_3(benchmark) -> None:
    test_data: str = """.....
.....
.##..
.##..
....."""
    assert benchmark(run, test_data)[0] == 1


def test_4(benchmark) -> None:
    test_data: str = """#.###
.##.#
##.##
.#.#.
.##.#"""
    assert benchmark(run, test_data)[0] == 1


def test_5(benchmark) -> None:
    test_data: str = """#..#
.##.
.##.
#..#"""
    assert benchmark(run, test_data)[0] == 2


def test_6(benchmark) -> None:
    test_data: str = """#...#
.....
..#.#
.....
#.#.#"""
    assert benchmark(run, test_data)[0] == 2


def test_7(benchmark) -> None:
    test_data: str = """#...#..
.......
..#...#
.......
#...#..
.......
..#...#"""
    assert benchmark(run, test_data)[0] == 2


def test_8(benchmark) -> None:
    test_data: str = """.##..
.##.#
.....
#.##.
..##."""
    assert benchmark(run, test_data)[0] == 2


def test_9(benchmark) -> None:
    test_data: str = """#.#.#
.....
#.#.#
.....
#.#.#"""
    assert benchmark(run, test_data)[0] == 5


def test_10(benchmark) -> None:
    test_data: str = """#####
#####
#####
#####
#####"""
    assert benchmark(run, test_data)[0] == 30


def test_11(benchmark) -> None:
    test_data: str = """#...#
.....
.....
.....
#...#"""
    assert benchmark(run, test_data)[1] == 1


def test_12(benchmark) -> None:
    test_data: str = """.#...
....#
.....
#....
...#."""
    assert benchmark(run, test_data)[1] == 1


def test_13(benchmark) -> None:
    test_data: str = """..#..
.....
#...#
.....
..#.."""
    assert benchmark(run, test_data)[1] == 1


def test_14(benchmark) -> None:
    test_data: str = """....#..
.......
#......
.......
......#
.......
..#...."""
    assert benchmark(run, test_data)[1] == 1


def test_15(benchmark) -> None:
    test_data: str = """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""
    assert benchmark(run, test_data)[1] == 6


def test_16(benchmark) -> None:
    test_data: str = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""
    assert benchmark(run, test_data)[1] == 6


def test_17(benchmark) -> None:
    test_data: str = """#.###
.##.#
##.##
.#.#.
.##.#"""
    assert benchmark(run, test_data)[1] == 5


def test_18(benchmark) -> None:
    test_data: str = """#######
#######
#######
#######
#######
#######
#######"""
    assert benchmark(run, test_data)[1] == 196
