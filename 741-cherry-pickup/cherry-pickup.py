class Solution:
    def cherryPickup(self, grid: List[List[int]]) -> int:
        n = len(grid)

        dp = [[-1] * n for _ in range(n)]
        dp[0][0] = grid[0][0]

        for k in range(1, 2 * n - 1):
            new_dp = [[-1] * n for _ in range(n)]

            for r1 in range(n):
                c1 = k - r1

                if c1 < 0 or c1 >= n or grid[r1][c1] == -1:
                    continue

                for r2 in range(n):
                    c2 = k - r2

                    if c2 < 0 or c2 >= n or grid[r2][c2] == -1:
                        continue

                    best = -1

                    for pr1 in (r1, r1 - 1):
                        for pr2 in (r2, r2 - 1):
                            if 0 <= pr1 < n and 0 <= pr2 < n:
                                best = max(best, dp[pr1][pr2])

                    if best == -1:
                        continue

                    cherries = grid[r1][c1]

                    if r1 != r2:
                        cherries += grid[r2][c2]

                    new_dp[r1][r2] = best + cherries

            dp = new_dp

        return max(0, dp[n - 1][n - 1])