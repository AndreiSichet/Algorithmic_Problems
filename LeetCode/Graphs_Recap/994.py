from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        q=deque()
        count=0
        time=0
        directions=[(1,0),(-1,0),(0,1),(0,-1)]
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c]==2:
                    q.append((r,c))
                if grid[r][c]==1:
                    count+=1
        if count==0:
            return 0
        if not q:
            return -1
        while q and count>0:
            size=len(q)
            for _ in range(size):
                row=q[0][0]
                col=q[0][1]
                q.popleft()
                for dr,dc in directions:
                    if row+dr<0 or row+dr>=len(grid) or col+dc<0 or col+dc>=len(grid[0]):
                        continue
                    if grid[row+dr][col+dc]==1:
                        grid[row+dr][col+dc]=2
                        count-=1
                        q.append((row+dr,col+dc))
            time+=1
        return -1 if count>0 else time