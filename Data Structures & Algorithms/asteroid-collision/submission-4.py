class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for a in asteroids:
            if a < 0:
                while stack and stack[-1] > 0:
                    if stack[-1] + a == 0:
                        stack.pop()
                        break
                    elif stack[-1] + a > 0:
                        break
                    else:
                        stack.pop()
                else:
                    stack.append(a)
            else:
                stack.append(a)

        return stack