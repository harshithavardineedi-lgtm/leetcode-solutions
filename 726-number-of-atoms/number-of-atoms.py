class Solution:
    def countOfAtoms(self, formula: str) -> str:
        stack = [{}]
        i = 0
        n = len(formula)

        while i < n:
            if formula[i] == '(':
                stack.append({})
                i += 1

            elif formula[i] == ')':
                current = stack.pop()
                i += 1

                start = i
                while i < n and formula[i].isdigit():
                    i += 1

                multiplier = int(formula[start:i] or 1)

                for atom, count in current.items():
                    stack[-1][atom] = stack[-1].get(atom, 0) + count * multiplier

            else:
                start = i
                i += 1

                while i < n and formula[i].islower():
                    i += 1

                atom = formula[start:i]

                start = i
                while i < n and formula[i].isdigit():
                    i += 1

                count = int(formula[start:i] or 1)

                stack[-1][atom] = stack[-1].get(atom, 0) + count

        result = ""

        for atom in sorted(stack[0]):
            result += atom
            if stack[0][atom] > 1:
                result += str(stack[0][atom])

        return result