"""Longest increasing subsequence length."""

from __future__ import annotations

from bisect import bisect_left


def lis_length(nums: list[int]) -> int:
    """Return the length of a strictly increasing subsequence."""
    tails: list[int] = []
    for num in nums:
        idx = bisect_left(tails, num)
        if idx == len(tails):
            tails.append(num)
        else:
            tails[idx] = num
    return len(tails)
