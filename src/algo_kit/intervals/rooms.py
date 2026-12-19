"""Minimum meeting rooms using a min-heap."""

from __future__ import annotations

import heapq


def min_meeting_rooms(intervals: list[tuple[int, int]]) -> int:
    """Return minimum concurrent rooms required to cover all intervals."""
    if not intervals:
        return 0
    ordered = sorted(intervals)
    ends: list[int] = []
    for start, end in ordered:
        if ends and ends[0] <= start:
            heapq.heapreplace(ends, end)
        else:
            heapq.heappush(ends, end)
    return len(ends)
