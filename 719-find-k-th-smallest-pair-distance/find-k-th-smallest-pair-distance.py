class Solution:
    def smallestDistancePair(self, nums: List[int], k: int) -> int:
        nums.sort()

        left = 0
        right = nums[-1] - nums[0]

        def count_pairs(distance):
            count = 0
            i = 0

            for j in range(len(nums)):
                while nums[j] - nums[i] > distance:
                    i += 1

                count += j - i

            return count

        while left < right:
            mid = (left + right) // 2

            if count_pairs(mid) >= k:
                right = mid
            else:
                left = mid + 1

        return left