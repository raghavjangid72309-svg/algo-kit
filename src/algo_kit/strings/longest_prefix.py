"""Longest common prefix."""

from __future__ import annotations


def longest_common_prefix(words: list[str]) -> str:
    """Return the longest common prefix among words."""
    if not words:
        return ""
    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix
