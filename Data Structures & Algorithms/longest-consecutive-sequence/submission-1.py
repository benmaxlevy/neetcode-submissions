class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        uniqueNums = set(nums)
        starts = set()

        for num in uniqueNums:
            if num-1 not in uniqueNums:
                starts.add(num)
        
        maxLen = 0
        for start in starts:
            curr = start
            currLen = 1
            while curr + 1 in uniqueNums:
                currLen += 1
                curr += 1
            
            maxLen = max(currLen, maxLen)

        return maxLen