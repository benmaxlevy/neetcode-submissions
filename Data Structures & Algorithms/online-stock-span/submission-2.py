class StockSpanner:

    def __init__(self):
        self.stack = []

    def next(self, price: int) -> int:
        nextSpan = 1

        while len(self.stack) > 0 and self.stack[-1][1] <= price:
            span, _ = self.stack.pop()
            nextSpan += span
        
        self.stack.append((nextSpan, price))
        
        return nextSpan
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)