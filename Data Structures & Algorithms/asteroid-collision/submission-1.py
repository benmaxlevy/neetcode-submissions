class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for i, asteroid in enumerate(asteroids):
            newDestroyed = False
            while not newDestroyed and len(stack) > 0 and (stack[-1] > 0 and asteroid < 0):
                newSize = abs(asteroid)
                otherSize = abs(stack[-1])

                if newSize == otherSize:
                    stack.pop()
                    newDestroyed = True
                elif newSize > otherSize:
                    # destroy old - pop
                    stack.pop()
                else:
                    # destroy only new
                    newDestroyed = True
            
            if not newDestroyed:
                stack.append(asteroid)
            
        return stack
