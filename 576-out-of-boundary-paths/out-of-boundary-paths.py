class Solution:
    def findPaths(self, m: int, n: int, maxMove: int, startRow: int, startColumn: int) -> int:
        MOD = 10**9 + 7

        dp = [[0] * n for _ in range(m)]
        dp[startRow][startColumn] = 1

        result = 0

        for _ in range(maxMove):
            new_dp = [[0] * n for _ in range(m)]

            for i in range(m):
                for j in range(n):
                    for di, dj in [(0,1), (0,-1), (1,0), (-1,0)]:
                        ni, nj = i + di, j + dj

                        if ni < 0 or ni >= m or nj < 0 or nj >= n:
                            result = (result + dp[i][j]) % MOD
                        else:
                            new_dp[ni][nj] = (
                                new_dp[ni][nj] + dp[i][j]
                            ) % MOD

            dp = new_dp

        return result    