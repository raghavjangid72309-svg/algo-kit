"""Integer square root via binary search."""

from __future__ import annotations


def isqrt_search(n: int) -> int:
    """Return floor(sqrt(n)) for non-negative integer n."""
    if n < 0:
        raise ValueError("n must be non-negative")
    lo, hi = 0, n
    ans = 0
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if mid * mid <= n:
            ans = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return ans
