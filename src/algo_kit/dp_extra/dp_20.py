"""Decode ways DP for numeric strings."""

from __future__ import annotations


def count_decode_ways(s: str) -> int:
    """Return number of ways to decode digits string s into A-Z."""
    if not s or s[0] == "0":
        return 0
    prev2, prev1 = 1, 1
    for i in range(1, len(s)):
        cur = prev1 if s[i] != "0" else 0
        two_digit = int(s[i - 1 : i + 1])
        if 10 <= two_digit <= 26:
            cur += prev2
        prev2, prev1 = prev1, cur
    return prev1
