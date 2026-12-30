class StockSpanner:

    def __init__(self):
        self.prices = []

    def next(self, price: int) -> int:
        days = 1
        while self.prices and self.prices[-1][0] <= price:
            p, d = self.prices.pop()
            days += d
        self.prices.append([price,days])
        return days

        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)