from __future__ import annotations

def solve(edges: list[tuple[int, int]]) -> bool:
    return any(u == v for u, v in edges)
