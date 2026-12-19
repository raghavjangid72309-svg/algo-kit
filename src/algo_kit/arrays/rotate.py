"""In-place array rotation via reversal."""

from __future__ import annotations


def rotate_right(nums: list[int], k: int) -> list[int]:
    """Return a new list rotated right by k positions."""
    n = len(nums)
    if n == 0:
        return []
    shift = k % n
    if shift == 0:
        return list(nums)
    return nums[-shift:] + nums[:-shift]
