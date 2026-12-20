from __future__ import annotations
def common_free_gaps(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not intervals: return []
    s = sorted(intervals)
    cur_l, cur_r = s[0]
    gaps: list[tuple[int, int]] = []
    for l, r in s[1:]:
        if l > cur_r: gaps.append((cur_r, l)); cur_l, cur_r = l, r
        else: cur_r = max(cur_r, r)
    return gaps
