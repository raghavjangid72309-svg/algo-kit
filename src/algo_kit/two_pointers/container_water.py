"""Two-pointer maximum water container solver."""

from __future__ import annotations


def max_area(heights: list[int]) -> int:
    """Return maximum water area formed by two vertical lines."""
    left, right = 0, len(heights) - 1
    best = 0
    while left < right:
        width = right - left
        height = heights[left] if heights[left] < heights[right] else heights[right]
        area = width * height
        if area > best:
            best = area
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best
