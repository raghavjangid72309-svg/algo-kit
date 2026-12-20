"""Two-pointer unique triplets summing to zero."""

from __future__ import annotations


def three_sum(nums: list[int]) -> list[list[int]]:
    """Return all unique sorted triplets [a, b, c] with a + b + c == 0."""
    sorted_nums = sorted(nums)
    n = len(sorted_nums)
    result: list[list[int]] = []

    for i in range(n - 2):
        if i > 0 and sorted_nums[i] == sorted_nums[i - 1]:
            continue
        if sorted_nums[i] > 0:
            break

        left, right = i + 1, n - 1
        while left < right:
            total = sorted_nums[i] + sorted_nums[left] + sorted_nums[right]
            if total == 0:
                result.append([sorted_nums[i], sorted_nums[left], sorted_nums[right]])
                left += 1
                right -= 1
                while left < right and sorted_nums[left] == sorted_nums[left - 1]:
                    left += 1
                while left < right and sorted_nums[right] == sorted_nums[right + 1]:
                    right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1

    return result
