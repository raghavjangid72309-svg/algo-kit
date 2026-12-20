from __future__ import annotations
from algo_kit.binary_search.lower_bound import lower_bound
from algo_kit.binary_search.upper_bound import upper_bound

def search_range(nums: list[int], target: int) -> list[int]:
    left = lower_bound(nums, target)
    if left == len(nums) or nums[left] != target:
        return [-1, -1]
    return [left, upper_bound(nums, target) - 1]
