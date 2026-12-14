class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [[0]*n for _ in range(m)]

        for i in range(m):
            sum_ = 0
            for j in range(n):
                if grid[i][j] == 0:
                    sum_ = 0
                else:
                    sum_+=grid[i][j]
                dp[i][j] = sum_

        for i in range(m):
            sum_ = 0
            for j in range(n-1, -1, -1):
                if grid[i][j] == 0:
                    sum_ = 0
                else:
                    sum_+=grid[i][j]
                dp[i][j] = min(dp[i][j], sum_)


        count = 0
        for i in range(m-1):
            for j in range(1, n-1):
                if dp[i][j] > 0:
                    for k in range(1, j+1):
                        if i + k < m and dp[i + k][j] > k:
                            count+=1
                        else:
                            break

        for i in range(m-1, 0, -1):
            for j in range(1, n-1):
                if dp[i][j] > 0:
                    for k in range(1, j+1):
                        if i - k >= 0 and dp[i - k][j] > k:
                            count+=1
                        else:
                            break

        return count
