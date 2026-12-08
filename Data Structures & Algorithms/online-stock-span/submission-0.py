class StockSpanner:

    def __init__(self):
        self.stack = []

    def next(self, price: int) -> int:        
        currSpan = 1

        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i] <= price:
                currSpan += 1
            else:
                # not consecutive anymore
                break

        self.stack.append(price)

        return currSpan



# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)