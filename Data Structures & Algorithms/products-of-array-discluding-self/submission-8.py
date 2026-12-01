class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)

        for i in range(len(nums)):
            if i == 0:
                prefix[0] = 1
            else:
                prefix[i] = nums[i - 1] * prefix[i - 1]

        for i in range(len(nums)-1, -1, -1):
            if i == len(nums) - 1:
                suffix[i] = 1
            else:
                suffix[i] = nums[i + 1] * suffix[i + 1]

        result = []

        for i in range(len(nums)):
            result.append(prefix[i] * suffix[i])

        return result