class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        count=0
        if len(arr)<k:
            return 0
        wnw_avg=0
        for i in range(k):
            wnw_avg+=arr[i]
        wnw_avg/=k
        if wnw_avg>=threshold:
            count+=1
        for right in range(k,len(arr)):
            left=right-k
            wnw_avg=wnw_avg-arr[left]/k+arr[right]/k
            if wnw_avg>=threshold:
                count+=1
        return count
        
         