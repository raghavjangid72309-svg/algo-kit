from __future__ import annotations

def solve(n: int, bit: int) -> int:
    return n & ~(1 << bit)
