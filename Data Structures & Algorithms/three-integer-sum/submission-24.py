class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        result = set()

        for k in range(len(nums)):
            if k > 0 and nums[k] == nums[k - 1]:
                continue

            elif nums[k] > 0:
                break

            i = k + 1
            j = len(nums) - 1

            while i < j:
                if -nums[k] > nums[i] + nums[j]:
                    i += 1
                
                elif -nums[k] < nums[i] + nums[j]:
                    j -= 1

                else:
                    result.add((nums[k], nums[i], nums[j]))
                    
                    i += 1
                    j -= 1

        return list(result)

