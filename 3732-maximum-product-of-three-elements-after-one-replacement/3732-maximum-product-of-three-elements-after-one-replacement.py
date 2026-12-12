class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort()
        n = len(nums)
        M = 100_000

        cand1 = nums[0] * nums[1] * M
        cand2 = nums[n - 1] * nums[n - 2] * M
        cand3 = nums[0] * nums[n - 1] * (-M)

        return max(cand1, cand2, cand3)
