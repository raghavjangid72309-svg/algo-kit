from __future__ import annotations
def car_pooling(trips: list[tuple[int, int, int]], capacity: int) -> bool:
    diff: dict[int, int] = {}
    for passengers, start, end in trips:
        diff[start] = diff.get(start, 0) + passengers
        diff[end] = diff.get(end, 0) - passengers
    cur = 0
    for _, delta in sorted(diff.items()):
        cur += delta
        if cur > capacity: return False
    return True
