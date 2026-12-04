class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maxLen = 0
        numSet = set(nums)
        starts = set()

        for num in nums:
            if num - 1 not in numSet:
                starts.add(num)

        currNum = None
        for num in starts:
            currLen = 1
            currNum = num

            while currNum + 1 in numSet:
                currLen += 1
                currNum += 1
            
            maxLen = max(maxLen, currLen)

        return maxLen