class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.price = [0] * 201
        for p, c in zip(products, prices):
            self.price[p] = c
        self.customers = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.customers += 1
        bill = 0
        for p, a in zip(product, amount):
            bill += self.price[p] * a

        if self.customers % self.n == 0:
            return bill * (100 - self.discount) / 100
        return float(bill)