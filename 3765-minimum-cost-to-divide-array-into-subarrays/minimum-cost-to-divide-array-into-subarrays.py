class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        dp = [None]*(n+1)
        def fn(j):
            if j >= n:
                return 0

            if dp[j] != None:
                return dp[j]
                
            res = float("inf")

            for idx in range(j, n):
                temp = prefix[idx]*(cost_prefix[idx] - cost_prefix[j-1]) + k*(cost_prefix[n-1] - cost_prefix[j-1])
                temp_res = fn(idx+1)
                res = min(res, temp + temp_res)

            dp[j] = res
            return res

        prefix = nums.copy()
        cost_prefix = cost.copy()
        for idx in range(1, n):
            prefix[idx]+=prefix[idx-1]
            cost_prefix[idx]+=cost_prefix[idx-1]

        cost_prefix.append(0)

        ans = fn(0)

        return ans
        