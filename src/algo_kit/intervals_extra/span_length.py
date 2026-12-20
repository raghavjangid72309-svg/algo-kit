from __future__ import annotations
def total_covered_length(intervals: list[tuple[int, int]]) -> int:
    if not intervals: return 0
    s = sorted(intervals)
    cur_l, cur_r, total = s[0][0], s[0][1], 0
    for l, r in s[1:]:
        if l <= cur_r: cur_r = max(cur_r, r)
        else: total += cur_r - cur_l; cur_l, cur_r = l, r
    return total + (cur_r - cur_l)
