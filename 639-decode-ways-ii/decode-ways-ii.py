class Solution:
    def numDecodings(self, s: str) -> int:
        MOD = 10**9 + 7

        def one(c):
            if c == '*':
                return 9
            if c == '0':
                return 0
            return 1

        def two(a, b):
            if a == '*' and b == '*':
                return 15
            if a == '*':
                return 2 if b <= '6' else 1
            if b == '*':
                return 9 if a == '1' else 6 if a == '2' else 0
            return 1 if 10 <= int(a + b) <= 26 else 0

        dp1, dp2 = 1, one(s[0])

        for i in range(1, len(s)):
            current = (
                one(s[i]) * dp2 +
                two(s[i-1], s[i]) * dp1
            ) % MOD

            dp1, dp2 = dp2, current

        return dp2