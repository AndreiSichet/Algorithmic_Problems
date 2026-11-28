import heapq
from collections import Counter,deque

class Solution:
    def leastInterval(self,tasks:list[str],n:int):
        freq=Counter(tasks)
        maxH=[-n for n in freq.values()]
        heapq.heapify(maxH)
        cooldown=deque()
        time=0
        while maxH or cooldown:
            time+=1
            if cooldown and cooldown[0][0]<=time:
                count=cooldown.popleft()[1]
                heapq.heappush(maxH,count)
            if maxH:
                count=heapq.heappop(maxH)
                count+=1
                if count<0:
                    cooldown.append((time+n+1,count))
        return time

