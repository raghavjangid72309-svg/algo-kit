"""Minimum coins for target amount."""

from __future__ import annotations


def min_coins(coins: list[int], amount: int) -> int:
    """Return minimum coins needed for amount, or -1 if impossible."""
    if amount < 0:
        raise ValueError("amount must be non-negative")
    if amount == 0:
        return 0
    inf = amount + 1
    dp = [inf] * (amount + 1)
    dp[0] = 0
    for coin in coins:
        if coin <= 0:
            continue
        for x in range(coin, amount + 1):
            if dp[x - coin] + 1 < dp[x]:
                dp[x] = dp[x - coin] + 1
    return -1 if dp[amount] == inf else dp[amount]
