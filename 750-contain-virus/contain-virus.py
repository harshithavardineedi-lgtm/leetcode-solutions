class Solution:
    def containVirus(self, isInfected: List[List[int]]) -> int:
        m, n = len(isInfected), len(isInfected[0])
        total_walls = 0

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while True:
            visited = [[False] * n for _ in range(m)]
            regions = []
            frontiers = []
            walls = []

            for i in range(m):
                for j in range(n):
                    if isInfected[i][j] == 1 and not visited[i][j]:
                        stack = [(i, j)]
                        visited[i][j] = True

                        region = []
                        frontier = set()
                        wall_count = 0

                        while stack:
                            r, c = stack.pop()
                            region.append((r, c))

                            for dr, dc in directions:
                                nr, nc = r + dr, c + dc

                                if 0 <= nr < m and 0 <= nc < n:
                                    if isInfected[nr][nc] == 0:
                                        frontier.add((nr, nc))
                                        wall_count += 1

                                    elif isInfected[nr][nc] == 1 and not visited[nr][nc]:
                                        visited[nr][nc] = True
                                        stack.append((nr, nc))

                        regions.append(region)
                        frontiers.append(frontier)
                        walls.append(wall_count)

            if not regions:
                break

            best = max(range(len(regions)), key=lambda x: len(frontiers[x]))

            if not frontiers[best]:
                break

            total_walls += walls[best]

            for i, region in enumerate(regions):
                if i == best:
                    for r, c in region:
                        isInfected[r][c] = -1
                else:
                    for r, c in frontiers[i]:
                        isInfected[r][c] = 1

        return total_walls