import heapq
import math
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        ans=[]
        dist=[]
        for point in points:
            distance=math.sqrt((point[0]**2)+(point[1]**2))
            dist.append([distance,point[0],point[1]])
        heapq.heapify(dist)
        for _ in range(k):
            a=heapq.heappop(dist)
            ans.append([a[1],a[2]])
        return ans