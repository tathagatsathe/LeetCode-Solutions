class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n = max([i for x in edges for i in x]) + 1
        adj = [[] for _ in range(n)]
        
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

            if len(adj[u]) == n - 2:
                return u

            if len(adj[v]) == n - 2:
                return v

        return 1