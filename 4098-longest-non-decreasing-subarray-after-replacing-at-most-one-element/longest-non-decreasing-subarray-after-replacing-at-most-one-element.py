class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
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