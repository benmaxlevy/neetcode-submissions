class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        result = []
        cutoff = len(nums) // 3
        map = defaultdict(int)

        for num in nums:
            map[num] += 1
        
        for key, value in map.items():
            if value > cutoff:
                result.append(key)
        
        return result
