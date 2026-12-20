from __future__ import annotations
from algo_kit.binary_search.lower_bound import lower_bound

def search_insert(nums: list[int], target: int) -> int:
    return lower_bound(nums, target)
