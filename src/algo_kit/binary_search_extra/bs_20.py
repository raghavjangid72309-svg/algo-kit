"""Minimum ship capacity to ship weights within days."""

from __future__ import annotations


def min_ship_capacity(weights: list[int], days: int) -> int:
    """Return minimum capacity needed to ship all weights in D days."""
    if not weights or days <= 0:
        raise ValueError("invalid weights or days")
    lo, hi = max(weights), sum(weights)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        needed_days = 1
        cur = 0
        for w in weights:
            if cur + w > mid:
                needed_days += 1
                cur = w
            else:
                cur += w
        if needed_days <= days:
            hi = mid
        else:
            lo = mid + 1
    return lo
