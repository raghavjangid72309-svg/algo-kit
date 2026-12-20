from __future__ import annotations

def solve(ivs: list[tuple[int, int]]) -> int:
    return min((s for s, _ in ivs), default=0)
