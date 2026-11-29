class Solution:
    def subsets(self,nums:list[int])->list[list[int]]:
        ans=[]
        subset=[]
        def backtrack(nums:list[int],i:int,ans:list[list[int]],subset:list[int])->None:
            if i==len(nums):
                ans.append(list(subset))
                return 
            subset.append(nums[i])
            backtrack(nums,i+1,ans,subset)
            subset.pop()
            backtrack(nums,i+1,ans,subset)
        backtrack(nums,0,ans,subset)
        return ans