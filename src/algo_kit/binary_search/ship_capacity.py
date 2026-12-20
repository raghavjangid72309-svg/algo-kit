from __future__ import annotations

def ship_within_days(weights: list[int], days: int) -> int:
    lo, hi = max(weights), sum(weights)
    while lo < hi:
        mid = (lo + hi) // 2
        needed = 1
        curr = 0
        for w in weights:
            if curr + w > mid:
                needed += 1
                curr = 0
            curr += w
        if needed <= days:
            hi = mid
        else:
            lo = mid + 1
    return lo
