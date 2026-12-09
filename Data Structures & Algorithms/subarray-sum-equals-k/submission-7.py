class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0
        exclusivePrefixSum = defaultdict(int)
        currSum = 0

        for num in nums:
            exclusivePrefixSum[currSum] += 1
            currSum += num

            needToRemove = currSum - k

            if needToRemove in exclusivePrefixSum:
                count += exclusivePrefixSum[needToRemove]

        return count