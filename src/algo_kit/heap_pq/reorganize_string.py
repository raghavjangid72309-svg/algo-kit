from __future__ import annotations
from collections import Counter
import heapq
def reorganize_string(s: str) -> str:
    h = [(-cnt, ch) for ch, cnt in Counter(s).items()]
    heapq.heapify(h)
    prev_cnt, prev_ch = 0, ""
    out: list[str] = []
    while h:
        cnt, ch = heapq.heappop(h)
        out.append(ch)
        if prev_cnt < 0: heapq.heappush(h, (prev_cnt, prev_ch))
        prev_cnt, prev_ch = cnt + 1, ch
    res = "".join(out)
    return res if len(res) == len(s) else ""
