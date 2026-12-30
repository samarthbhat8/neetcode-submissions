class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for i in range(len(s)):
            stack.append(s[i])

            if s[i] == "]":
                stack.pop()
                string = ""
                while stack[-1] != "[":
                    string = stack.pop() + string
                stack.pop()

                k = ""
                while stack and stack[-1] in "0123456789":
                    k = stack.pop() + k
                stack.append(int(k) * string)

        return "".join(stack)
                