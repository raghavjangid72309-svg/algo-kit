from __future__ import annotations

def solve(u: int, v: int) -> tuple[int, int]:
    return (min(u, v), max(u, v))
