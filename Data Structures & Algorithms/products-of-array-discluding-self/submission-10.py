class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # construct prefix, postfix
        prefix = []
        postfix = [1] * len(nums)
        result = [1] * len(nums)

        for i in range(len(nums)):
            if i == 0:
                prefix.append(1)
            else:
                prefix.append(prefix[i - 1] * nums[i - 1])

        for i in range(len(nums) - 1, -1, -1):
            if i == len(nums) - 1:
                pass
            else:
                postfix[i] = postfix[i + 1] * nums[i + 1]
            result[i] = prefix[i] * postfix[i]

        return result
        
        # # mult. vertically
        # for i in range(len(nums)):
        #     result.append(prefix[i] * postfix[i])

        # return result