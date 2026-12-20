from __future__ import annotations

def max_min_distance(stalls: list[int], k: int) -> int:
    pos = sorted(stalls)
    lo, hi = 1, pos[-1] - pos[0]
    ans = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        placed = 1
        last = pos[0]
        for p in pos[1:]:
            if p - last >= mid:
                placed += 1
                last = p
        if placed >= k:
            ans = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return ans
