class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed))

        stack = []

        for i in range(len(cars)):
            timeToTarget = (target - cars[i][0]) / cars[i][1]

            while len(stack) > 0 and timeToTarget >= stack[-1]:
                stack.pop()

            stack.append(timeToTarget)

        return len(stack)