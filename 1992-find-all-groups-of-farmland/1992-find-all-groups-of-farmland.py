class Solution:
    def findFarmland(self, land):
        m, n = len(land), len(land[0])
        result = []
        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    if (i > 0 and land[i-1][j] == 1) or (j > 0 and land[i][j-1] == 1):
                        continue
                    r2, c2 = i, j
                    while c2 < n and land[i][c2] == 1:
                        c2 += 1
                    while r2 < m and land[r2][j] == 1:
                        r2 += 1
                    result.append([i, j, r2 - 1, c2 - 1])
        return result