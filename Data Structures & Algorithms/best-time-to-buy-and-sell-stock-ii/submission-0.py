class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        buyPrice = prices[0]

        for i in range(len(prices) - 1):
            if buyPrice > prices[i + 1]:
                # abandon current trade (immediate future value < buyPrice)
                profit += prices[i] - buyPrice
                buyPrice = prices[i + 1]
            elif prices[i + 1] > buyPrice:
                # sell (immediate future value > buyPrice)
                profit += prices[i + 1] - buyPrice
                buyPrice = prices[i + 1]
            # else (implicitly - hold [same price immediately in the future - could fold into elif but not needed])


        return profit
