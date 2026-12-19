"""Find element appearing once while others appear twice."""

from __future__ import annotations

from functools import reduce
from operator import xor


def single_number(nums: list[int]) -> int:
    """Return the unique element using XOR reduction."""
    if not nums:
        raise ValueError("nums must be non-empty")
    return reduce(xor, nums)
