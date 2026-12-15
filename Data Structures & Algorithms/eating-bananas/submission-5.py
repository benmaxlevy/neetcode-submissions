class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        leftK = 1
        rightK = max(piles)

        minK = math.inf

        while leftK <= rightK:
            mid = (rightK + leftK) // 2

            # calc num hrs to eat using rate of mid
            # num hrs: ceiling(# bananas / mid)

            totalHrs = 0
            for bananas in piles:
                totalHrs += math.ceil(bananas / mid)
            
            if totalHrs > h:
                # need more k
                leftK = mid + 1
            else:
                # need fewer k (or try)
                minK = min(minK, mid)
                rightK = mid - 1

        return minK