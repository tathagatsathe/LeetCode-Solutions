class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        flat_list = [item for sublist in operations for item in sublist]
        max_element = max(max(nums), max(flat_list))
        indexes = [None]*(max_element + 1)

        n = len(nums)

        for i in range(n):
            indexes[nums[i]] = i

        for old, new in operations:
            nums[indexes[old]] = new
            indexes[new] = indexes[old]
            indexes[old] = None

        return nums
