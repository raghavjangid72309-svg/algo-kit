"""Maximum non-adjacent sum (House Robber)."""

from __future__ import annotations


def rob_houses(values: list[int]) -> int:
    """Return maximum sum without picking adjacent elements."""
    prev2 = 0
    prev1 = 0
    for val in values:
        cur = max(prev1, prev2 + val)
        prev2, prev1 = prev1, cur
    return prev1
