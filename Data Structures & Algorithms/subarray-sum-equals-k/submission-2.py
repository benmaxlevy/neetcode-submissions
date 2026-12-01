class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSums = defaultdict(int)
        curr = 0
        result = 0

        for num in nums:
            prefixSums[curr] += 1

            curr += num

            neededPrefix = curr - k
            if neededPrefix in prefixSums:
                result += prefixSums[neededPrefix]

            
        return result