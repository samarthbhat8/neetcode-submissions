class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for a in asteroids:
            done = False
            while stack and stack[-1] > 0 and a < 0:
                if stack[-1] == abs(a):
                    stack.pop()
                    done = True
                    break
                elif stack[-1] > abs(a):
                    done = True
                    break
                else:
                    stack.pop()

            if not done:
                stack.append(a)

        return stack