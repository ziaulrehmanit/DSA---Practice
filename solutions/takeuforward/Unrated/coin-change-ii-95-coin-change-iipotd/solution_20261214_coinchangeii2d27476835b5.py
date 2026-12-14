class Solution:
    def count(self, coins, N, amount):
        mod = 10**9 + 7
        dp = [0] * (amount + 1)
        dp[0] = 1

        for coin in coins:
            for curr in range(coin, amount + 1):
                dp[curr] = (dp[curr] + dp[curr - coin]) % mod

        return dp[amount]
