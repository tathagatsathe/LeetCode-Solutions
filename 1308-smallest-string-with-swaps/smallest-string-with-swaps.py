from collections import defaultdict

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False

        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1

        return True

    def connected(self, x, y):
        return self.find(x) == self.find(y)

    def get_sets(self):
        groups = defaultdict(list)
        for i in range(len(self.parent)):
            groups[self.find(i)].append(i)
        return list(groups.values())

    def get_subset_array(self):
        return [self.find(i) for i in range(len(self.parent))]

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        uf = UnionFind(n)

        ans = []

        for x, y in pairs:
            uf.union(x, y)

        subset_arr = uf.get_subset_array()

        map_ = defaultdict(list)
        index_ = defaultdict(list)
        for i in range(n):
            map_[subset_arr[i]].append(s[i])
            index_[subset_arr[i]] = 0

        for key in map_:
            map_[key] = sorted(map_[key])

        for i in range(n):
            ans.append(map_[subset_arr[i]][index_[subset_arr[i]]])
            index_[subset_arr[i]]+=1

        return "".join(ans)

        
        