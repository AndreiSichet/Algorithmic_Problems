class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current=nums[0]
        best=nums[0]
        for i in range(1,len(nums)):
            current=max(current+nums[i],nums[i])
            best=max(best,current)
        return best