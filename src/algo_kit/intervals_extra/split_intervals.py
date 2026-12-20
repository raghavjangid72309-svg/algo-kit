from __future__ import annotations
def count_non_overlapping(intervals: list[tuple[int, int]]) -> int:
    if not intervals: return 0
    s = sorted(intervals, key=lambda x: x[1])
    count, end = 1, s[0][1]
    for l, r in s[1:]:
        if l >= end: count += 1; end = r
    return count
