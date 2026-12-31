class Solution:
    def pyramidTransition(self, bottom: str, allowed: List[str]) -> bool:
        from collections import defaultdict

        mapping = defaultdict(list)

        for item in allowed:
            mapping[item[:2]].append(item[2])

        memo = {}

        def dfs(row):
            if len(row) == 1:
                return True

            if row in memo:
                return memo[row]

            next_row = []

            def build(index):
                if index == len(row) - 1:
                    return dfs("".join(next_row))

                pair = row[index:index + 2]

                for char in mapping[pair]:
                    next_row.append(char)

                    if build(index + 1):
                        return True

                    next_row.pop()

                return False

            memo[row] = build(0)
            return memo[row]

        return dfs(bottom)