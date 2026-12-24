class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        map = {0: -1}
        maxLen = 0
        currSum = 0

        for i, num in enumerate(nums):
            curr = -1 if num == 0 else 1

            currSum += curr

            if currSum in map:
                maxLen = max(maxLen, i - map[currSum])
            else:
                map[currSum] = i

        return maxLen