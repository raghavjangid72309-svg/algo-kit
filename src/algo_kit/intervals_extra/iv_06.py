from __future__ import annotations

def solve(ivs: list[tuple[int, int]]) -> int:
    return max((e for _, e in ivs), default=0)
