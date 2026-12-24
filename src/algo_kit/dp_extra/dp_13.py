"""Target sum subset counting DP."""

from __future__ import annotations


def count_target_sum_ways(nums: list[int], target: int) -> int:
    """Return number of ways to assign +/- to nums to reach target."""
    total = sum(nums)
    if abs(target) > total or (total + target) % 2 != 0:
        return 0
    subset_sum = (total + target) // 2
    dp = [0] * (subset_sum + 1)
    dp[0] = 1
    for x in nums:
        for s in range(subset_sum, x - 1, -1):
            dp[s] += dp[s - x]
    return dp[subset_sum]
