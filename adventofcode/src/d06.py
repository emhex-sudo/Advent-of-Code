"""
Solution for day 6 of the 2026 Advent of Code calendar.
Run it with the command `python -m adventofcode run_solution 6` from the project root.
"""

from typing import Dict, Set, List
from collections import deque
from itertools import permutations, product
from adventofcode.typesAOC import Solution


def parse(data: str) -> Dict[int, Set[int]]:
    graph: Dict[int, Set[int]] = {}

    for line in data.splitlines():
        node, connections = line.split("-")
        graph.setdefault(int(node), set())

        for neighbour in connections.split(","):
            graph[int(node)].add(int(neighbour))
            graph.setdefault(int(neighbour), set()).add(int(node))

    return graph


def bfs(graph: Dict[int, Set[int]], start: int) -> Dict[int, int]:
    distances = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()

        for neighbour in graph[node]:
            if neighbour not in distances:
                distances[neighbour] = distances[node] + 1
                queue.append(neighbour)

    return distances


def part1(graph: Dict[int, Set[int]]) -> int:
    corners: List[int] = [node for node, neighbours in graph.items() if len(neighbours) == 2]
    distances: List[List[Dict[int, int]]] = [bfs(graph, corner) for corner in corners]
    side = int(len(graph) ** 0.5)
    middle_distance = side - 1
    for node in graph:
        if all(distance[node] == middle_distance for distance in distances):
            return node



def cross(a: tuple[int, int], b: tuple[int, int]) -> int:
    return a[0] * b[1] - a[1] * b[0]


def part2(graph: Dict[int, Set[int]], test: bool) -> tuple[int, int]:
    corners = [node for node, connections in graph.items() if len(connections) == 2]

    side = int(len(graph) ** 0.5)
    length = side - 1

    distances = {corner: bfs(graph, corner) for corner in corners}

    a = corners[0]
    d = next(corner for corner in corners if distances[a][corner] == 2 * length)
    b, c = [corner for corner in corners if corner not in (a, d)]

    positions = {}

    for node in graph:
        da = distances[a][node]
        db = distances[b][node]
        dc = distances[c][node]

        positions[node] = (
            (da - db + length) // 2,
            (da - dc + length) // 2,
        )

    # Reference points.
    p1 = positions[1]
    p2 = positions[2]
    p3 = positions[3]

    u = (p2[0] - p1[0], p2[1] - p1[1])
    v = (p3[0] - p1[0], p3[1] - p1[1])

    # Target reference vectors.
    U = (-1, 2) if test else (-18, 29)
    V = (1, 0) if test else (9, 5)

    determinant = cross(u, v)

    if determinant == 0:
        raise ValueError("Reference vectors are collinear")

    # M = T * S^-1.
    numerators = (
        U[0] * v[1] - V[0] * u[1],
        V[0] * u[0] - U[0] * v[0],
        U[1] * v[1] - V[1] * u[1],
        V[1] * u[0] - U[1] * v[0],
    )

    if any(n % determinant for n in numerators):
        raise ValueError("Transformation is not an integer matrix")

    m00, m01, m10, m11 = (n // determinant for n in numerators)

    # Validate grid rotation/reflection.
    if (
        any(n not in (-1, 0, 1) for n in (m00, m01, m10, m11))
        or abs(m00) + abs(m01) != 1
        or abs(m10) + abs(m11) != 1
        or abs(m00) + abs(m10) != 1
        or abs(m01) + abs(m11) != 1
    ):
        raise ValueError("Invalid grid transformation")

    # Transform target ID.
    target = 7 if test else 2026
    px, py = positions[target]
    rx, ry = px - p1[0], py - p1[1]

    origin = (11, 20) if test else (47, 30)

    return (
        origin[0] + m00 * rx + m01 * ry,
        origin[1] + m10 * rx + m11 * ry,
    )


def run(data: str, test: bool = False) -> Solution:
    graph: Dict[int, Set[int]] = parse(data)
    return (part1(graph), part2(graph, test))
