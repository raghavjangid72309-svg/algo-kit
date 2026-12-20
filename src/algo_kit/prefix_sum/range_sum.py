from __future__ import annotations
from algo_kit.prefix_sum.build_prefix import build_prefix_sums

def range_sum(nums: list[int], left: int, right: int) -> int:
    if left < 0 or right >= len(nums) or left > right:
        raise ValueError("invalid range")
    prefix = build_prefix_sums(nums)
    return prefix[right + 1] - prefix[left]
