class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        m = max(nums) - min(nums)
        prime = [True] * (m+1)

        for i in range(2 , isqrt(m) + 1):
            if prime[i]:
                for j in range(i *i , m+1 , i):
                    prime[j] = False

        dp = {}

        for x in nums:
            best = 1
            for y in dp:
                d = abs(x-y)
                if d >= 2 and prime[d]:
                    best = max(best , dp[y]+1)
            dp[x] = best
        return max(dp.values())