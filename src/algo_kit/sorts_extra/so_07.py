"""K-th smallest element via quickselect."""

from __future__ import annotations


def kth_smallest(nums: list[int], k: int) -> int:
    """Return k-th (1-indexed) smallest element in nums."""
    if not nums or k < 1 or k > len(nums):
        raise ValueError("invalid nums or k")
    arr = list(nums)
    target = k - 1
    left, right = 0, len(arr) - 1
    while left <= right:
        pivot = arr[right]
        store = left
        for i in range(left, right):
            if arr[i] <= pivot:
                arr[store], arr[i] = arr[i], arr[store]
                store += 1
        arr[store], arr[right] = arr[right], arr[store]
        if store == target:
            return arr[store]
        if store < target:
            left = store + 1
        else:
            right = store - 1
    raise RuntimeError("unreachable")
