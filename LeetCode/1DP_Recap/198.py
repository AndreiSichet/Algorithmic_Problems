class Solution:
    def rob(self, nums: list[int]) -> int:
        dp=nums
        if len(nums)==1:
            return nums[0]
        dp[1]=max(dp[1],dp[0])
        for i in range(2,len(dp)):
            dp[i]=max(dp[i-1],dp[i-2]+dp[i])
        return dp[len(dp)-1]