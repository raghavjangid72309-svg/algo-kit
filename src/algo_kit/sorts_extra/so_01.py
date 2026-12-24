"""Shell sort helper."""

from __future__ import annotations


def shell_sort(nums: list[int]) -> list[int]:
    """Return a new sorted list using Shell sort with Ciura-like gaps."""
    arr = list(nums)
    n = len(arr)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        gap //= 2
    return arr
