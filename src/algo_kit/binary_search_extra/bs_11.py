"""First-true predicate binary search helper."""

from __future__ import annotations

from collections.abc import Callable


def first_true(lo: int, hi: int, pred: Callable[[int], bool]) -> int | None:
    """Return smallest x in [lo, hi] where pred(x) is True, or None."""
    if lo > hi:
        return None
    ans: int | None = None
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if pred(mid):
            ans = mid
            hi = mid - 1
        else:
            lo = mid + 1
    return ans
