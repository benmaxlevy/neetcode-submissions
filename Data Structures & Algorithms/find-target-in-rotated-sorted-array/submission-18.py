class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if len(nums) == 1:
            return 0 if nums[0] == target else -1

        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid
            elif nums[left] == target:
                return left
            elif nums[right] == target:
                return right

            if nums[left] < nums[mid]:
                # left sorted
                if target > nums[left] and target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            elif nums[right] > nums[mid]:
                # right sorted
                if target < nums[right] and target > nums[mid]:
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                # target is not within either block
                break

        return -1