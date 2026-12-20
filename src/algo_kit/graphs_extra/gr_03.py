from __future__ import annotations

def solve(edges: list[tuple[int, int]]) -> set[int]:
    nodes: set[int] = set()
    for u, v in edges:
        nodes.add(u); nodes.add(v)
    return nodes
