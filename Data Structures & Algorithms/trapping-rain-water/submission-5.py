class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1

        maxHL = height[left]
        maxHR = height[right]

        total = 0

        while left < right:
            if height[left] < height[right]:
                left += 1
                maxHL = max(maxHL, height[left])
                total += max(0, (min(maxHL, maxHR) - height[left]))
            else:
                right -= 1
                maxHR = max(maxHR, height[right])
                total += max(0, (min(maxHL, maxHR) - height[right]))

        return total