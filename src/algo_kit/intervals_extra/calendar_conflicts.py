from __future__ import annotations
def conflict_indices(events: list[tuple[int, int]]) -> list[int]:
    indexed = sorted(enumerate(events), key=lambda x: x[1][0])
    out: list[int] = []
    max_end = -10**18
    for idx, (s, e) in indexed:
        if s < max_end: out.append(idx)
        max_end = max(max_end, e)
    return sorted(out)
