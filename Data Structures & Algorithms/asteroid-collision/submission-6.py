class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for a in asteroids:
            done = True
            while stack and stack[-1] > 0 and a < 0:
                if stack[-1] == abs(a):
                    stack.pop()
                    done = False
                    break
                elif stack[-1] > abs(a):
                    done = False
                    break
                else:
                    stack.pop()

            if done:
                stack.append(a)

        return stack