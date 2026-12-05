from collections import Counter
class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        freq=Counter()
        freq[0]=1
        running=0
        count=0
        for num in nums:
            running+=num
            count+=freq[running-k]
            freq[running]+=1
        return count