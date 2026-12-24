"""Maximize minimum distance between m placed positions."""

from __future__ import annotations


def max_min_distance(positions: list[int], m: int) -> int:
    """Return largest possible minimum distance placing m items."""
    pts = sorted(positions)
    if m < 2 or len(pts) < m:
        raise ValueError("need at least m positions")
    lo, hi = 1, pts[-1] - pts[0]
    ans = 0
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        placed = 1
        last = pts[0]
        for p in pts[1:]:
            if p - last >= mid:
                placed += 1
                last = p
        if placed >= m:
            ans = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return ans
