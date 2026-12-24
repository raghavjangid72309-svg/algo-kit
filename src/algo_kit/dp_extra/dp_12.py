"""Partition equal subset sum DP."""

from __future__ import annotations


def can_partition_equal_subset(nums: list[int]) -> bool:
    """Return True if nums can be partitioned into two equal-sum subsets."""
    total = sum(nums)
    if total % 2 != 0:
        return False
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True
    for x in nums:
        if x > target:
            continue
        for s in range(target, x - 1, -1):
            if dp[s - x]:
                dp[s] = True
    return dp[target]
