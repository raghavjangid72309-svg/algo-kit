from __future__ import annotations

def solve(adj: dict[int, list[int]], u: int) -> int:
    return len(adj.get(u, []))
