from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        def parse_lengths(s: str, idx: int):
            lengths = []
            val = 0
            for k in range(idx, min(idx + 3, len(s))):
                if not s[k].isdigit():
                    break
                val = val * 10 + int(s[k])
                lengths.append((val, k + 1))
            return lengths

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n and j == m:
                return diff == 0

            # 1. Expand digits in s1
            if i < n and s1[i].isdigit():
                for val, ni in parse_lengths(s1, i):
                    if dfs(ni, j, diff + val):
                        return True

            # 2. Expand digits in s2
            if j < m and s2[j].isdigit():
                for val, nj in parse_lengths(s2, j):
                    if dfs(i, nj, diff - val):
                        return True

            # 3. Match letters / absorb pending diff
            if diff > 0 and j < m and s2[j].isalpha():
                return dfs(i, j + 1, diff - 1)
            if diff < 0 and i < n and s1[i].isalpha():
                return dfs(i + 1, j, diff + 1)
            if diff == 0 and i < n and j < m and s1[i] == s2[j]:
                return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)
