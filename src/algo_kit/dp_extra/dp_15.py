"""Word break segmentation DP."""

from __future__ import annotations


def can_word_break(s: str, word_dict: list[str]) -> bool:
    """Return True if s can be segmented into words from word_dict."""
    words = set(word_dict)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True
    max_len = max((len(w) for w in words), default=0)
    for i in range(1, n + 1):
        for j in range(max(0, i - max_len), i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[n]
