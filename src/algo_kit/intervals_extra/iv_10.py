from __future__ import annotations

def solve(ivs: list[tuple[int, int]]) -> list[int]:
    return [e - s for s, e in ivs]
