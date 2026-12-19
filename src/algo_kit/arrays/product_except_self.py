"""Prefix/suffix product without division."""

from __future__ import annotations


def product_except_self(nums: list[int]) -> list[int]:
    """Return product of all elements except nums[i] for each index i."""
    n = len(nums)
    out = [1] * n
    prefix = 1
    for i in range(n):
        out[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):
        out[i] *= suffix
        suffix *= nums[i]
    return out
