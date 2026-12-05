class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        result = 0
        currPre = 0
        pre = defaultdict(int)

        for num in nums:
            pre[currPre] += 1
            currPre += num
            toRemove = currPre - k
            if toRemove in pre:
                result += pre[toRemove]

        return result