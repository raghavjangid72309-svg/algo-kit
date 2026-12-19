"""Insert and merge an interval into a sorted non-overlapping list."""

from __future__ import annotations


def insert_interval(
    intervals: list[tuple[int, int]],
    new_interval: tuple[int, int],
) -> list[tuple[int, int]]:
    """Insert new_interval into sorted non-overlapping intervals and merge overlaps."""
    start, end = new_interval
    left: list[tuple[int, int]] = []
    right: list[tuple[int, int]] = []
    for cur_start, cur_end in intervals:
        if cur_end < start:
            left.append((cur_start, cur_end))
        elif cur_start > end:
            right.append((cur_start, cur_end))
        else:
            start = min(start, cur_start)
            end = max(end, cur_end)
    return left + [(start, end)] + right
