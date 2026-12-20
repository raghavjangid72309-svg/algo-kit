from __future__ import annotations

def solve(ivs: list[tuple[int, int]]) -> bool:
    s = sorted(ivs)
    return all(s[i][1] <= s[i + 1][0] for i in range(len(s) - 1))
