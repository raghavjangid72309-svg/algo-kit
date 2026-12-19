"""Linear search implementation."""

from __future__ import annotations

from typing import TypeVar

T = TypeVar("T")


def linear_search(items: list[T], target: T) -> int:
    """Return the first index of target, or -1 if not found."""
    for idx, item in enumerate(items):
        if item == target:
            return idx
    return -1
