"""Sliding window maximum using monotonic deque."""

from __future__ import annotations

from collections import deque


def sliding_window_max(nums: list[int], k: int) -> list[int]:
    """Return maximum value for every sliding window of size k."""
    if not nums or k <= 0:
        return []
    window: deque[int] = deque()
    out: list[int] = []
    for i, val in enumerate(nums):
        while window and window[0] <= i - k:
            window.popleft()
        while window and nums[window[-1]] <= val:
            window.pop()
        window.append(i)
        if i >= k - 1:
            out.append(nums[window[0]])
    return out
