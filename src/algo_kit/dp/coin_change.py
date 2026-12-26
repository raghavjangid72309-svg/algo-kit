def coin_change(coins, amount):
    dp = [float('inf')] * (amount + 1); dp[0] = 0
    for c in coins:
        for a in range(c, amount + 1):
            dp[a] = min(dp[a], dp[a - c] + 1)
    return -1 if dp[amount] == float('inf') else int(dp[amount])
