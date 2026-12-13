class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1

        maxLeft = height[left]
        maxRight = height[right]

        result = 0

        while left < right:
            if maxLeft <= maxRight:
                # calc left
                result += max(0, maxLeft - height[left])
                left += 1
            elif maxRight < maxLeft:
                result += max(0, maxRight - height[right])
                right -= 1

            maxLeft = max(maxLeft, height[left])
            maxRight = max(maxRight, height[right])        

        return result
