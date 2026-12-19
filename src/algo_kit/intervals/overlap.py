"""Interval overlap detection."""

from __future__ import annotations


def can_attend_all(intervals: list[tuple[int, int]]) -> bool:
    """Return True if no two intervals overlap."""
    ordered = sorted(intervals)
    for (_, prev_end), (cur_start, _) in zip(ordered, ordered[1:]):
        if cur_start < prev_end:
            return False
    return True
