from __future__ import annotations

def solve(path: list[int]) -> bool:
    return len(path) == len(set(path))
