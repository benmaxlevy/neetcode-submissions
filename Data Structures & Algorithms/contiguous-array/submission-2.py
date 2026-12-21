class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        deltaMap = { 0: -1 }

        maxLen = 0

        currDiff = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                currDiff -= 1
            else:
                currDiff += 1

            if currDiff in deltaMap:
                maxLen = max(maxLen, i - deltaMap[currDiff])

            if currDiff not in deltaMap:
                deltaMap[currDiff] = i

        return maxLen
