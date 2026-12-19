"""Check if s2 contains any permutation of s1."""

from __future__ import annotations

from collections import Counter


def check_inclusion(s1: str, s2: str) -> bool:
    """Return True if any substring of s2 is an anagram of s1."""
    n, m = len(s1), len(s2)
    if n > m:
        return False
    need = Counter(s1)
    window = Counter(s2[:n])
    if window == need:
        return True
    for i in range(n, m):
        window[s2[i]] += 1
        left = s2[i - n]
        window[left] -= 1
        if window[left] == 0:
            del window[left]
        if window == need:
            return True
    return False
