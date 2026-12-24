"""Last-false predicate binary search helper."""

from __future__ import annotations

from collections.abc import Callable


def last_false(lo: int, hi: int, pred: Callable[[int], bool]) -> int | None:
    """Return largest x in [lo, hi] where pred(x) is False, or None."""
    if lo > hi:
        return None
    ans: int | None = None
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if not pred(mid):
            ans = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return ans
