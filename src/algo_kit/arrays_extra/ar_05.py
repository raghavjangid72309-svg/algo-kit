"""Boyer-Moore majority element helper."""

from __future__ import annotations


def majority_element(nums: list[int]) -> int | None:
    """Return element appearing strictly more than n//2 times, or None."""
    candidate = None
    count = 0
    for x in nums:
        if count == 0:
            candidate = x
            count = 1
        elif x == candidate:
            count += 1
        else:
            count -= 1
    if candidate is None:
        return None
    return candidate if nums.count(candidate) > len(nums) // 2 else None
