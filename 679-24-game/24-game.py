class Solution:
    def judgePoint24(self, cards: List[int]) -> bool:

        def backtrack(nums):
            if len(nums) == 1:
                return abs(nums[0] - 24) < 1e-6

            for i in range(len(nums)):
                for j in range(len(nums)):
                    if i == j:
                        continue

                    remaining = [
                        nums[k] for k in range(len(nums))
                        if k != i and k != j
                    ]

                    a, b = nums[i], nums[j]

                    results = [a + b, a - b, a * b]

                    if abs(b) > 1e-6:
                        results.append(a / b)

                    for value in results:
                        if backtrack(remaining + [value]):
                            return True

            return False

        return backtrack([float(x) for x in cards])