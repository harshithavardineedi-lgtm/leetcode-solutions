class Solution:
    def minStickers(self, stickers: List[str], target: str) -> int:
        from collections import Counter

        n = len(target)
        dp = {0: 0}

        sticker_counts = [Counter(s) for s in stickers]

        for mask in range(1 << n):
            if mask not in dp:
                continue

            for sticker in sticker_counts:
                new_mask = mask
                available = sticker.copy()

                for i, ch in enumerate(target):
                    if not (new_mask & (1 << i)) and available[ch] > 0:
                        new_mask |= (1 << i)
                        available[ch] -= 1

                if new_mask not in dp or dp[new_mask] > dp[mask] + 1:
                    dp[new_mask] = dp[mask] + 1

        return dp.get((1 << n) - 1, -1)