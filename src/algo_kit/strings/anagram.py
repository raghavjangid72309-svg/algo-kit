"""Anagram check."""

from __future__ import annotations

from collections import Counter


def is_anagram(first: str, second: str) -> bool:
    """Return True if first and second are anagrams of each other."""
    return Counter(first) == Counter(second)
