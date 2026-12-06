from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        n = len(pairs)
    
        indegree = defaultdict(int)
        outdegree = defaultdict(int)
        adj = defaultdict(list)
        
        for x, y in pairs:
            adj[x].append(y)
            indegree[y]+=1
            outdegree[x]+=1

        startNode = pairs[0][0]

        for key in outdegree:
            if outdegree[key] - indegree[key] == 1:
                startNode = key

        stack = [startNode]
        path = []

        while stack:
            curr = stack[-1]
            if len(adj[curr]) > 0:
                stack.append(adj[curr].pop())
            else:
                path.append(stack.pop())

        ans = []

        for i in range(len(path)-1, 0, -1):
            ans.append([path[i], path[i-1]])

        return ans
        