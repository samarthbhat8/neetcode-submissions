class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for a in asteroids:
            incoming = True
            while stack and stack[-1] > 0 and a < 0 and incoming:
                if stack[-1] == abs(a):
                    stack.pop()
                    incoming = False
                elif stack[-1] > abs(a):
                    incoming = False
                else:
                    stack.pop()

            if incoming:
                stack.append(a)

        return stack