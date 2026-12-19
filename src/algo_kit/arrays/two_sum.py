"""Two-sum index lookup using a hash map."""

from __future__ import annotations


def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    """Return indices (i, j) with i < j such that nums[i] + nums[j] == target."""
    seen: dict[int, int] = {}
    for idx, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return (seen[complement], idx)
        seen[value] = idx
    return None
