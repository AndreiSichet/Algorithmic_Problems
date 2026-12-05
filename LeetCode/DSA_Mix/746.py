class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        dp=[0]*(len(cost)+1)
        dp[0]=cost[0]
        dp[1]=cost[1]
        for i in range(2,len(cost)+1):
            step_cost=cost[i] if i<=len(cost)-1 else 0
            dp[i]+=min(dp[i-1],dp[i-2])+step_cost
        return dp[len(cost)] 