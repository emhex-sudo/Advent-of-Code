"""
Solution for day 5 of the 2026 Advent of Code calendar.
Run it with the command `python -m adventofcode run_solution 5` from the project root.
"""

from adventofcode.typesAOC import Solution


def part1(data: str) -> int:
    buttons = []

    for b in data.split():
        b = b[1:-1]

        if b == 'oct':
            buttons.append((6, 0, 0))
        elif b == 'bksp':
            buttons.append((7, 0, 0))
        elif '->' in b:
            a, c = map(int, b.split('->'))
            buttons.append((4, a, c))
        elif b[0] == '*':
            buttons.append((2, int(b[1:]), 0))
        elif b[0] == '/':
            buttons.append((3, int(b[1:]), 0))
        else:
            buttons.append((1, int(b), 0))

    states = {0}

    for _ in range(3):
        new = set(states)

        for n in states:
            s = str(n)

            for op, a, b in buttons:
                if op == 1:
                    new.add(n * 10 + a if n else a)
                elif op == 2:
                    new.add(n * a)
                elif op == 3:
                    new.add(n // a)
                elif op == 4:
                    new.add(int(s.replace(str(a), str(b))))
                elif op == 6:
                    new.add(int(oct(n)[2:]))
                else:
                    new.add(int(s[:-1] or '0'))

        states = new

    return sum(states)


def part2(data: str) -> int:
    buttons = []

    for b in data.split():
        b = b[1:-1]

        if b == 'oct':
            buttons.append((6, 0, 0))
        elif b == 'bksp':
            buttons.append((7, 0, 0))
        elif '->' in b:
            a, c = map(int, b.split('->'))
            buttons.append((4, a, c))
        elif b[0] == '*':
            buttons.append((2, int(b[1:]), 0))
        elif b[0] == '/':
            buttons.append((3, int(b[1:]), 0))
        else:
            buttons.append((1, int(b), 0))

    seen = bytearray(10000)
    seen[0] = 1

    stack = [0]
    total = 0

    while stack:
        n = stack.pop()
        s = str(n)

        for op, a, b in buttons:
            if op == 1:
                v = n * 10 + a if n else a
            elif op == 2:
                v = n * a
            elif op == 3:
                v = n // a
            elif op == 4:
                v = int(s.replace(str(a), str(b)))
            elif op == 6:
                v = int(oct(n)[2:])
            else:
                v = n // 10

            if v < 10000 and not seen[v]:
                seen[v] = 1
                total += v
                stack.append(v)

    return total


def run(data: str) -> Solution:
    return (part1(data), part2(data))
