class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.product_price_map = {}
        self.customerCount = 0

        for i in range(len(products)):
            self.product_price_map[products[i]] = prices[i]
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customerCount+=1
        bill = sum([self.product_price_map[product[i]]*amount[i] for i in range(len(product))])

        if self.customerCount % self.n == 0:
            return bill * ((100 - self.discount) / 100)

        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)