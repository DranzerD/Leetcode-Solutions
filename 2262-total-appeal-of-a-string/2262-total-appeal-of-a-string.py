class Solution:
    def appealSum(self, s: str) -> int:
        ans = 0
        curr = 0
        last = [-1] * 26

        for i, ch in enumerate(s):
            idx = ord(ch) - ord("a")
            curr += i - last[idx]
            ans += curr
            last[idx] = i

        return ans
