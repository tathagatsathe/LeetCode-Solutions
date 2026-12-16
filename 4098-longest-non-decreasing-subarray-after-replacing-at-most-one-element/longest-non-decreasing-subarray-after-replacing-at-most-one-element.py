class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1

        prefix = [1]*n
        suffix = [1]*n

        for i in range(1, n):
            if nums[i] >= nums[i-1]:
                prefix[i] = prefix[i-1]+1

        for i in range(n-2, -1, -1):
            if nums[i+1] >= nums[i]:
                suffix[i] = suffix[i+1]+1

        ans = max(ans, max(prefix), max(suffix))

        for i in range(n):
            if i-1>=0 and i+1<n and nums[i-1] <= nums[i+1]:
                ans = max(ans, prefix[i-1] + suffix[i+1] + 1)
            else:
                if i + 1 < n:
                    ans = max(ans, suffix[i+1] + 1)
                if i - 1 >= 0:
                    ans = max(ans, prefix[i-1] + 1)

        return ans

        ans = curr_len = i = 1
        replaced_idx = -1

        while i < n:
            if nums[i] >= nums[i-1]:
                curr_len+=1
            else:
                if i+1 < n and nums[i+1] >= nums[i-1]:
                    curr_len = i - replaced_idx
                    replaced_idx = i - 1
                else:
                    if i-2>=0 and nums[i] >= nums[i-2]:
                        curr_len = i - replaced_idx
                    else:
                        ans = max(ans, i - replaced_idx)
                        curr_len = 2
                    replaced_idx = i - 1
            ans = max(curr_len, ans)
            i+=1

        return ans