"""Jump search implementation."""

from __future__ import annotations

import math
from typing import TypeVar

T = TypeVar("T")


def jump_search(items: list[T], target: T) -> int:
    """Return an index of target in a sorted list using jump search, or -1."""
    n = len(items)
    if n == 0:
        return -1
    step = max(1, int(math.isqrt(n)))
    prev = 0
    while prev < n and items[min(step, n) - 1] < target:  # type: ignore[operator]
        prev = step
        step += max(1, int(math.isqrt(n)))
        if prev >= n:
            return -1
    for i in range(prev, min(step, n)):
        if items[i] == target:
            return i
    return -1
