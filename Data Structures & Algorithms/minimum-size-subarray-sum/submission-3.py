class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        s = 0
        result = math.inf
        left = 0
        for right in range(len(nums)):
            s += nums[right]

            if s >= target:
                result = min(result, right - left + 1)

            while s - nums[left] >= target:
                s -= nums[left]
                left += 1

                result = min(result, right - left + 1)
            
        return result if result != math.inf else 0


        # 2, 3, 8, 9, 14 -> 14-1 =13 -> 