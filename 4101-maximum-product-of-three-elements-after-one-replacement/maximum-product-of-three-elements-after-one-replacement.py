class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        max_product_of_two = max(abs(nums[0]*nums[1]), abs(nums[-1]*nums[-2]), abs(nums[0]*nums[-1]))

        return max(10**5 * max_product_of_two, -10**5 * max_product_of_two)