class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans=[]
        comb=[]
        def backtrack(nums,i,ans,comb,sum):
            if i==len(nums):
                return 
            if sum==target:
                ans.append(list(comb))
                return
            elif sum+nums[i]>target:
                backtrack(nums,i+1,ans,comb,sum)
            else:
                comb.append(nums[i])
                backtrack(nums,i,ans,comb,sum+nums[i])
                comb.pop()
                backtrack(nums,i+1,ans,comb,sum)
        backtrack(candidates,0,ans,comb,0)
        return ans