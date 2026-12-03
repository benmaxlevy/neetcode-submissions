class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # construct prefix, postfix
        prefix = []
        result = [1] * len(nums)

        for i in range(len(nums)):
            if i == 0:
                prefix.append(1)
            else:
                prefix.append(prefix[i - 1] * nums[i - 1])

        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            if i == len(nums) - 1:
                pass
            else:
                postfix *= nums[i + 1]
            result[i] = prefix[i] * postfix

        return result