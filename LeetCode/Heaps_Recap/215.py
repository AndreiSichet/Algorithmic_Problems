import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        maxH=[-n for n in nums]
        heapq.heapify(maxH)
        for _ in range(k-1):
            heapq.heappop(maxH)
        return -maxH[0]