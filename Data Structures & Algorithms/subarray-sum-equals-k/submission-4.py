class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = defaultdict(int)

        currSum = 0
        result = 0
        for num in nums:
            prefix[currSum] += 1
            currSum += num
            need = currSum - k
            if need in prefix:
                result += prefix[need]
            
        print(prefix)
        return result