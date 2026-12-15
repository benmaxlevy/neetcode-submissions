class Solution:
    def findMin(self, nums: List[int]) -> int:
        result = math.inf

        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            result = min(result, nums[mid], nums[left], nums[right])
            
            if nums[right] < nums[mid]:
                if nums[left] < nums[mid] and nums[left] < nums[right]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[left] < nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        
        return result