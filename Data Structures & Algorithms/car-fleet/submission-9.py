class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        stack = []

        for p, s in cars:
            timeToTarget = (target - p) / s

            if len(stack) == 0 or stack[-1] < timeToTarget:
                stack.append(timeToTarget)

        return len(stack)