import heapq
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        maxH=[-n for n in stones]
        heapq.heapify(maxH)
        while len(maxH)>1:
            first=heapq.heappop(maxH)
            second=heapq.heappop(maxH)
            if first!=second:
                heapq.heappush(maxH,first-second)
        return -maxH[0] if maxH else 0
