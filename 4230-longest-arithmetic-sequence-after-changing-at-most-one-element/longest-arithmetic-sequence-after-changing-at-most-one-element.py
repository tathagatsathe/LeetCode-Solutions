class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        diff_array = []
        suffix = [1]*(n-1)
        prefix = [1]*(n-1)

        for i in range(1, n):
            diff_array.append(nums[i] - nums[i-1])

        # print(diff_array)

        for i in range(n-3,-1,-1):
            if diff_array[i] == diff_array[i+1]:
                suffix[i] = suffix[i+1] + 1

        for i in range(1, n-1):
            if diff_array[i] == diff_array[i-1]:
                prefix[i] = prefix[i-1] + 1

        # print(prefix)
        # print(suffix)

        ans = max(max(prefix), max(suffix))


        for i in range(n-1):
            if i >= 3 and diff_array[i] == diff_array[i-3] and diff_array[i-1] + diff_array[i-2] == 2*diff_array[i]:
                ans = max(ans, prefix[i-3] + suffix[i] + 3)


            ans = max(ans, suffix[i] + min(i + 1, 2))

            ans = max(ans, prefix[i] + min(n-1-i, 2))

            if i >= 2 and diff_array[i-2] + diff_array[i-1] == 2*diff_array[i]:
                ans = max(ans, suffix[i] + 3)

            if i >= 2 and diff_array[i] + diff_array[i-1] == 2*diff_array[i-2]:
                ans = max(ans, prefix[i-2] + 3)


        return ans



# 0 4 1
# 1 4 1
# 2 4 1
# 3 - 2

# 4 - 2 - 1
