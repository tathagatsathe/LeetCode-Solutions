class UnionFind:
    def __init__(self, n):
        self.friend = list(range(n))
        self.rank = [0]*n
        self.count = n

    def find(self, u):
        if self.friend[u] != u:
            self.friend[u] = self.find(self.friend[u])
        return self.friend[u]

    def union(self, u, v):
        root_u, root_v = self.find(u), self.find(v)

        if root_u == root_v:
            return False

        if self.rank[root_u] < self.rank[root_v]:
            self.friend[root_u] = root_v
        elif self.rank[root_u] > self.rank[root_v]:
            self.friend[root_v] = root_u
        else:
            self.friend[root_v] = root_u
            self.rank[root_u] += 1

        self.count -= 1
        return True

    def getAllFriends(self, u):
        target_root = self.find(u)
        return [i for i in range(len(self.friend)) if self.find(i) == target_root]

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

        restrict = [[False]*n for _ in range(n)]
        uf = UnionFind(n)
        
        for u, v in restrictions:
            restrict[u][v] = True
            restrict[v][u] = True

        ans = []

        for u, v in requests:
            if restrict[u][v]:
                ans.append(False)
                continue

            friends_u = uf.getAllFriends(u)
            friends_v = uf.getAllFriends(v)
            
            can_be_friends = True
            for x in friends_u:
                for y in friends_v:
                    if restrict[x][y]:
                        can_be_friends = False
                        break
                if can_be_friends == False:
                    break

            if can_be_friends:
                uf.union(u, v)
            ans.append(can_be_friends)
            
        
        return ans