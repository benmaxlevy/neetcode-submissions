class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        candidate1 = None
        count1 = 0

        candidate2 = None
        count2 = 0

        for num in nums:
            isCandidate1 = candidate1 == num
            isCandidate2 = candidate2 == num

            if isCandidate1:
                count1 += 1
            elif isCandidate2:
                count2 += 1
            elif count1 >= 1 and count2 >= 1:
                count1 -= 1
                count2 -= 1
            elif count1 == 0:
                count1 = 1
                candidate1 = num
            else:
                count2 = 1
                candidate2 = num

        # verification round
        count1 = 0
        count2 = 0

        for num in nums:
            if num == candidate1:
                count1 += 1
            elif num == candidate2:
                count2 += 1

        result = []

        if count1 > len(nums) // 3:
            result.append(candidate1)
        if count2 > len(nums) // 3:
            result.append(candidate2)

        return result


