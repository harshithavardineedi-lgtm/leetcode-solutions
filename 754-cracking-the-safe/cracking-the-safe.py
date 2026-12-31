class Solution:
    def crackSafe(self, n: int, k: int) -> str:
        seen = set()
        result = []

        def dfs(node):
            for digit in range(k):
                password = node + str(digit)

                if password not in seen:
                    seen.add(password)
                    dfs(password[1:])
                    result.append(str(digit))

        dfs("0" * (n - 1))

        return "0" * (n - 1) + "".join(result[::-1])