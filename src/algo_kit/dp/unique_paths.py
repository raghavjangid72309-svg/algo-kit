"""Grid unique paths count."""

from __future__ import annotations


def unique_paths(rows: int, cols: int) -> int:
    """Count paths from top-left to bottom-right moving only right/down."""
    if rows <= 0 or cols <= 0:
        raise ValueError("rows and cols must be positive")
    dp = [1] * cols
    for _ in range(1, rows):
        for c in range(1, cols):
            dp[c] += dp[c - 1]
    return dp[-1]
