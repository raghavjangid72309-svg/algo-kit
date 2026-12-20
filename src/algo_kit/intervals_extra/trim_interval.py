from __future__ import annotations
def clamp_interval(interval: tuple[int, int], bounds: tuple[int, int]) -> tuple[int, int] | None:
    lo = max(interval[0], bounds[0])
    hi = min(interval[1], bounds[1])
    return (lo, hi) if lo <= hi else None
