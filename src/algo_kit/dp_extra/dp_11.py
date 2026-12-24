"""Rod cutting maximum revenue DP."""

from __future__ import annotations


def cut_rod_max_revenue(prices: list[int], length: int) -> int:
    """Return maximum revenue obtainable by cutting a rod of given length."""
    if length < 0:
        raise ValueError("length must be non-negative")
    dp = [0] * (length + 1)
    for i in range(1, length + 1):
        best = 0
        for cut in range(1, min(i, len(prices)) + 1):
            best = max(best, prices[cut - 1] + dp[i - cut])
        dp[i] = best
    return dp[length]
