"""Count inversions via merge sort."""

from __future__ import annotations


def count_inversions(nums: list[int]) -> int:
    """Return number of index pairs (i, j) with i < j and nums[i] > nums[j]."""

    def sort_and_count(arr: list[int]) -> tuple[list[int], int]:
        if len(arr) <= 1:
            return arr, 0
        mid = len(arr) // 2
        left, inv_l = sort_and_count(arr[:mid])
        right, inv_r = sort_and_count(arr[mid:])
        merged: list[int] = []
        i = j = inv = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                inv += len(left) - i
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged, inv_l + inv_r + inv

    _, total = sort_and_count(nums)
    return total
