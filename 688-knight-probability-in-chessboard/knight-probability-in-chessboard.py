class Solution:
    def knightProbability(self, n: int, k: int, row: int, column: int) -> float:
        moves = [
            (2, 1), (2, -1),
            (-2, 1), (-2, -1),
            (1, 2), (1, -2),
            (-1, 2), (-1, -2)
        ]

        dp = [[0] * n for _ in range(n)]
        dp[row][column] = 1

        for _ in range(k):
            new_dp = [[0] * n for _ in range(n)]

            for i in range(n):
                for j in range(n):
                    if dp[i][j] > 0:
                        for dx, dy in moves:
                            x = i + dx
                            y = j + dy

                            if 0 <= x < n and 0 <= y < n:
                                new_dp[x][y] += dp[i][j] / 8

            dp = new_dp

        return sum(map(sum, dp))