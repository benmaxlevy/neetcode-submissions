class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        heights.append(0)
        stack = []

        maxArea = 0

        for i, height in enumerate(heights):
            while len(stack) > 0 and heights[stack[-1]] > height:
                heightToCheck = heights[stack.pop()]
                width = i - stack[-1] - 1 if len(stack) > 0 else i
                maxArea = max(maxArea, heightToCheck * width)
            
            stack.append(i)

        return maxArea