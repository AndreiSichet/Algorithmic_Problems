class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        graph=[[] for _ in range(n)]
        for edge in edges:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])
        visited=set()
        def dfs(node):
            if node==destination:
                return True
            if node in visited:
                return False
            visited.add(node)
            for neighbor in graph[node]:
                if dfs(neighbor):
                    return True
            return False
        return dfs(source)