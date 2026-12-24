"""Integer nth root via binary search."""

from __future__ import annotations


def nth_root_floor(n: int, k: int) -> int:
    """Return largest integer r such that r**k <= n."""
    if k <= 0:
        raise ValueError("k must be positive")
    if n < 0:
        raise ValueError("n must be non-negative")
    lo, hi = 0, n
    ans = 0
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        val = mid ** k
        if val <= n:
            ans = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return ans
