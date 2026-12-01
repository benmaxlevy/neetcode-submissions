class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        result = []

        for k in range(len(nums) - 2):
            left = k + 1
            right = len(nums) - 1
            target = -nums[k]

            if k > 0 and nums[k] == nums[k - 1]:
                continue

            while left < right:
                if nums[left] + nums[right] < target:
                    left += 1
                elif nums[left] + nums[right] > target:
                    right -= 1
                else:
                    result.append([nums[left], nums[k], nums[right]])
                    left += 1
                    right -= 1
                    
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
                    


        return result