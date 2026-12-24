"""Longest palindromic subsequence length DP."""

from __future__ import annotations


def longest_palindromic_subseq_len(s: str) -> int:
    """Return length of longest palindromic subsequence in s."""
    n = len(s)
    if n == 0:
        return 0
    dp = [1] * n
    for i in range(n - 2, -1, -1):
        prev = 0
        for j in range(i + 1, n):
            temp = dp[j]
            if s[i] == s[j]:
                dp[j] = 2 + prev
            else:
                dp[j] = max(dp[j], dp[j - 1])
            prev = temp
    return dp[-1]
