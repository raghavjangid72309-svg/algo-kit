"""Three-way partition helper for 0, 1, 2."""

from __future__ import annotations


def sort_colors(nums: list[int]) -> list[int]:
    """Return a new list sorted with Dutch National Flag in O(n)."""
    arr = list(nums)
    low = mid = 0
    high = len(arr) - 1
    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        else:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1
    return arr
