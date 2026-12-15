class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        rowWiseSum = [[0]*n for _ in range(m)]

        for i in range(m):
            sum_ = 0
            for j in range(n):
                sum_+=land[i][j]
                if land[i][j] == 0:
                    sum_ = 0
                rowWiseSum[i][j] = sum_

        colWiseSum = [[0]*n for _ in range(m)]

        for i in range(n):
            sum_ = 0
            for j in range(m):
                sum_+=land[j][i]
                if land[j][i] == 0:
                    sum_ = 0
                colWiseSum[j][i] = sum_

        ans = []

        for i in range(m):
            for j in range(n):
                if rowWiseSum[i][j] == 1 and colWiseSum[i][j] == 1:
                    k = j + 1
                    while k < n:
                        if rowWiseSum[i][k] == 0:
                            break
                        k+=1
                    k-=1
                    l = i + 1
                    while l < m:
                        if colWiseSum[l][k] == 0:
                            break
                        l+=1
                    l-=1
                    ans.append([i,j,l,k])

        return ans