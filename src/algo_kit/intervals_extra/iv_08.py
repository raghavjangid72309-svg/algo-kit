from __future__ import annotations

def solve(ivs: list[tuple[int, int]], x: int) -> int:
    return sum(1 for s, e in ivs if s <= x <= e)
