class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        parent=[i for i in range(len(edges)+1)]
        def find(x):
            if x==parent[x]:
                return x
            return find(parent[x])
        def union(x,y):
            parent[find(y)]=find(x)
        for a,b in edges:
            if find(a)==find(b):
                return [a,b]
            union(a,b)