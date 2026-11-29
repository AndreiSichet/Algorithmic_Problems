from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph={}
        for i in range(numCourses):
            graph[i]=[]
        for pre in prerequisites:
            graph[pre[1]].append(pre[0])
        indegree=[0]*numCourses
        for pre in prerequisites:
            indegree[pre[0]]+=1
        q=deque()
        for i,e in enumerate(indegree):
            if e==0:
                q.append(i)
        completed=0
        while q:
            course=q[0]
            q.popleft()
            completed+=1
            for neigh in graph[course]:
                indegree[neigh]-=1
                if indegree[neigh]==0:
                    q.append(neigh)
        return completed==numCourses
