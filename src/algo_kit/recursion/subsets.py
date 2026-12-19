"""Power set / subsets via backtracking."""

from __future__ import annotations


def subsets(nums: list[int]) -> list[list[int]]:
    """Return all subsets of nums."""
    result: list[list[int]] = []
    current: list[int] = []

    def backtrack(index: int) -> None:
        if index == len(nums):
            result.append(list(current))
            return
        backtrack(index + 1)
        current.append(nums[index])
        backtrack(index + 1)
        current.pop()

    backtrack(0)
    return result
