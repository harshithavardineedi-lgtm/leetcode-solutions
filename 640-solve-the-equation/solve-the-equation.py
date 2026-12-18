class Solution:
    def solveEquation(self, equation: str) -> str:
        left, right = equation.split('=')

        def evaluate(s):
            x = 0
            num = 0
            sign = 1
            i = 0

            while i < len(s):
                if s[i] == '+':
                    sign = 1
                    i += 1
                elif s[i] == '-':
                    sign = -1
                    i += 1
                else:
                    j = i

                    while j < len(s) and s[j].isdigit():
                        j += 1

                    if j < len(s) and s[j] == 'x':
                        coeff = int(s[i:j]) if j > i else 1
                        x += sign * coeff
                        i = j + 1
                    else:
                        x = x
                        num += sign * int(s[i:j])
                        i = j

            return x, num

        a, b = evaluate(left)
        c, d = evaluate(right)

        coeff = a - c
        value = d - b

        if coeff == 0:
            return "Infinite solutions" if value == 0 else "No solution"

        return "x=" + str(value // coeff)