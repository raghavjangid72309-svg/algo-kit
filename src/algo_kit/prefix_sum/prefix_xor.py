from __future__ import annotations

def xor_queries(nums: list[int], queries: list[tuple[int, int]]) -> list[int]:
    px = [0]
    for x in nums:
        px.append(px[-1] ^ x)
    return [px[r + 1] ^ px[l] for l, r in queries]
