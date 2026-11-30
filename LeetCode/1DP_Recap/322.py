class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp=[0]*(amount+1)
        for i in range(1,amount+1):
            dp[i]=float('inf')
        for i in range(amount+1):
            for coin in coins:
                if i-coin<0:
                    continue
                dp[i]=min(dp[i],dp[i-coin]+1)
        return -1 if dp[amount]==float('inf') else dp[amount]
        