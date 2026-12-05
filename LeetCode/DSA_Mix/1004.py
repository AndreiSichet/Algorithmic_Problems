class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        count1=0
        count0=0
        left=0
        ans=0
        for right in range(len(nums)):
            if nums[right]==1:
                count1+=1
            else:
                count0+=1
            while count0>k:
                if nums[left]==1:
                    count1-=1
                else:
                    count0-=1
                left+=1
            ans=max(ans,right-left+1)
        return ans