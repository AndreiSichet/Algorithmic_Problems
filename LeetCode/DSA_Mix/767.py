from collections import Counter
import heapq
class Solution:
    def reorganizeString(self, s: str) -> str:
        if len(s)==1:
            return s
        freq=Counter()
        for c in s:
            freq[c]+=1
        heap=[]
        for k,v in freq.items():
            heap.append([-v,k])
        heapq.heapify(heap)
        ans=""
        prev=None
        while heap or prev:
            if prev and not heap:
                return ""
            temp=heapq.heappop(heap)
            ans+=temp[1]
            temp[0]+=1
            if prev:
                heapq.heappush(heap,prev)
                prev=None
            if temp[0]!=0:
                prev=temp
        return ans
