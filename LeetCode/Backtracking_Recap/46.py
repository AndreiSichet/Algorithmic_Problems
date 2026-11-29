class Solution:
    def permute(self,nums:list[int])->list[list[int]]:
        ans=[]
        perm=[]
        used=set()
        def backtrack():
            if len(perm)==len(nums):
                ans.append(list(perm))
                return
            for x in nums:
                if x in used:
                    continue
                else:
                    used.add(x)
                    perm.append(x)
                    backtrack()
                    used.discard(x)
                    perm.pop()
        backtrack()
        return ans