"""Minimum intervals to remove for non-overlapping set."""

from __future__ import annotations


def erase_overlap_intervals(intervals: list[tuple[int, int]]) -> int:
    """Return minimum removals so remaining intervals do not overlap."""
    if not intervals:
        return 0
    ordered = sorted(intervals, key=lambda item: item[1])
    removals = 0
    prev_end = ordered[0][1]
    for start, end in ordered[1:]:
        if start < prev_end:
            removals += 1
        else:
            prev_end = end
    return removals
