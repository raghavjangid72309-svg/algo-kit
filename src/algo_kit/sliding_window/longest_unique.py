"""Longest substring without repeating characters."""

from __future__ import annotations


def length_of_longest_substring(s: str) -> int:
    """Return length of longest substring with unique characters."""
    last_seen: dict[str, int] = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best
