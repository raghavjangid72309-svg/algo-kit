"""Count palindromic substrings using expand-around-center DP."""

from __future__ import annotations


def count_palindromic_substrings(s: str) -> int:
    """Return total number of palindromic substrings in s."""
    n = len(s)
    total = 0

    def expand(left: int, right: int) -> int:
        cnt = 0
        while left >= 0 and right < n and s[left] == s[right]:
            cnt += 1
            left -= 1
            right += 1
        return cnt

    for i in range(n):
        total += expand(i, i)
        total += expand(i, i + 1)
    return total
