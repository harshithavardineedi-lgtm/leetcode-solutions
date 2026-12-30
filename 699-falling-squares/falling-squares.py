class Solution:
    def fallingSquares(self, positions: List[List[int]]) -> List[int]:
        intervals = []
        result = []
        max_height = 0

        for left, size in positions:
            right = left + size
            height = size

            for l, r, h in intervals:
                if left < r and right > l:
                    height = max(height, h + size)

            intervals.append((left, right, height))

            max_height = max(max_height, height)
            result.append(max_height)

        return result