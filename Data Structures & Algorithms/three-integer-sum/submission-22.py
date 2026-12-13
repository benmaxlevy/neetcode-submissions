class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        result = set()

        for k in range(len(nums)):
            i = k + 1
            j = len(nums) - 1

            while i < j:
                if -nums[k] > nums[i] + nums[j]:
                    i += 1
                
                if -nums[k] < nums[i] + nums[j]:
                    j -= 1

                if -nums[k] == nums[i] + nums[j] and k != i != j:
                    result.add((nums[k], nums[i], nums[j]))
                    
                    i += 1
                    j -= 1

        return list(result)

