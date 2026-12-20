from __future__ import annotations

def apply_range_increments(n: int, updates: list[tuple[int, int, int]]) -> list[int]:
    diff = [0] * (n + 1)
    for l, r, val in updates:
        diff[l] += val
        if r + 1 < n:
            diff[r + 1] -= val
    out = []
    curr = 0
    for i in range(n):
        curr += diff[i]
        out.append(curr)
    return out
