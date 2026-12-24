"""Burst balloons maximum coins DP."""

from __future__ import annotations


def max_burst_coins(nums: list[int]) -> int:
    """Return maximum coins collected by bursting balloons in nums."""
    vals = [1, *nums, 1]
    n = len(vals)
    dp = [[0] * n for _ in range(n)]
    for gap in range(2, n):
        for left in range(n - gap):
            right = left + gap
            best = 0
            for k in range(left + 1, right):
                gain = vals[left] * vals[k] * vals[right] + dp[left][k] + dp[k][right]
                if gain > best:
                    best = gain
            dp[left][right] = best
    return dp[0][n - 1]
