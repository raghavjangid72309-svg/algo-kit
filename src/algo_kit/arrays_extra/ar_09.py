"""First missing positive integer helper."""

from __future__ import annotations


def first_missing_positive(nums: list[int]) -> int:
    """Return smallest missing positive integer in O(n) time."""
    arr = list(nums)
    n = len(arr)
    for i in range(n):
        while 1 <= arr[i] <= n and arr[arr[i] - 1] != arr[i]:
            target = arr[i] - 1
            arr[i], arr[target] = arr[target], arr[i]
    for i, x in enumerate(arr):
        if x != i + 1:
            return i + 1
    return n + 1
