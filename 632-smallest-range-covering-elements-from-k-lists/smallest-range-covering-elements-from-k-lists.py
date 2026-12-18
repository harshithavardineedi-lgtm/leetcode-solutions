import heapq

class Solution:
    def smallestRange(self, nums):
        heap = []
        max_val = float('-inf')

        for i in range(len(nums)):
            heapq.heappush(heap, (nums[i][0], i, 0))
            max_val = max(max_val, nums[i][0])

        best_range = [float('-inf'), float('inf')]

        while True:
            min_val, list_idx, element_idx = heapq.heappop(heap)

            if max_val - min_val < best_range[1] - best_range[0]:
                best_range = [min_val, max_val]

            if element_idx + 1 == len(nums[list_idx]):
                break

            next_val = nums[list_idx][element_idx + 1]

            max_val = max(max_val, next_val)

            heapq.heappush(
                heap,
                (next_val, list_idx, element_idx + 1)
            )

        return best_range