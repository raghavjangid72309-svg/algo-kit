from __future__ import annotations

def solve(n: int, edges: list[tuple[int, int]]) -> bool:
    return len(edges) >= n - 1 if n > 0 else True
