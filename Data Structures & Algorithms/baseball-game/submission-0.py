class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for o in range(len(operations)):
            if operations[o] == "+":
                stack.append(stack[-2] + stack[-1])
            elif operations[o] == "C":
                stack.pop()
            elif operations[o] == "D":
                stack.append(stack[-1] * 2)
            else:
                stack.append(int(operations[o]))

        return sum(stack)