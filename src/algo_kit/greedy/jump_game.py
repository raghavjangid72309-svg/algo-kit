"""Reachability check for jump arrays."""

from __future__ import annotations


def can_reach_end(nums: list[int]) -> bool:
    """Return True if the last index is reachable from index 0."""
    farthest = 0
    for i, jump in enumerate(nums):
        if i > farthest:
            return False
        if i + jump > farthest:
            farthest = i + jump
    return True
