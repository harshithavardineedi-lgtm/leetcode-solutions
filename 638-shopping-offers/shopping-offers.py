class Solution:
    def shoppingOffers(self, price, special, needs):
        from functools import lru_cache

        @lru_cache(None)
        def dfs(needs):
            cost = sum(
                needs[i] * price[i]
                for i in range(len(price))
            )

            for offer in special:
                new_needs = tuple(
                    needs[i] - offer[i]
                    for i in range(len(price))
                )

                if min(new_needs) >= 0:
                    cost = min(
                        cost,
                        offer[-1] + dfs(new_needs)
                    )

            return cost

        return dfs(tuple(needs))