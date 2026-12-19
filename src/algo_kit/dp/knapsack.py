"""0/1 knapsack dynamic programming."""

from __future__ import annotations


def knapsack_01(weights: list[int], values: list[int], capacity: int) -> int:
    """Return maximum total value for non-negative capacity."""
    if len(weights) != len(values):
        raise ValueError("weights and values must have equal length")
    if capacity < 0:
        raise ValueError("capacity must be non-negative")
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        if w < 0:
            raise ValueError("weights must be non-negative")
        for cap in range(capacity, w - 1, -1):
            candidate = dp[cap - w] + v
            if candidate > dp[cap]:
                dp[cap] = candidate
    return dp[capacity]
