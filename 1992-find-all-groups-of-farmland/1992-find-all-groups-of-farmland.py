class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows, cols = len(land), len(land[0])
        res = []

        for r in range(rows):
            for c in range(cols):
                if land[r][c] == 1:
                    top_ok = (r == 0 or land[r - 1][c] == 0)
                    left_ok = (c == 0 or land[r][c - 1] == 0)
                    if top_ok and left_ok:
                        r2, c2 = r, c
                        while c2 + 1 < cols and land[r][c2 + 1] == 1:
                            c2 += 1
                        while r2 + 1 < rows and land[r2 + 1][c] == 1:
                            r2 += 1
                        res.append([r, c, r2, c2])

        return res
