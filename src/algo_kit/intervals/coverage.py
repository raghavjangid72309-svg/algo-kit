"""Total length covered by merged intervals."""

from __future__ import annotations


def covered_length(intervals: list[tuple[int, int]]) -> int:
    """Return total integer span covered by the union of intervals."""
    if not intervals:
        return 0
    ordered = sorted(intervals)
    cur_start, cur_end = ordered[0]
    total = 0
    for start, end in ordered[1:]:
        if start <= cur_end:
            cur_end = max(cur_end, end)
        else:
            total += max(0, cur_end - cur_start)
            cur_start, cur_end = start, end
    total += max(0, cur_end - cur_start)
    return total
