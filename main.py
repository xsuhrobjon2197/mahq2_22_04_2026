#2-m
class OnlineShop:
    def __init__(self, product_name, price, quantity):
        self.product_name = product_name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity

    def apply_discount(self, percent):
        total = self.total_price()
        discount_amount = total * (percent / 100)
        return total - discount_amount

shop = OnlineShop("Telefon", 10000, 3)

jami = shop.total_price()
chegirma_bilan = shop.apply_discount(10)

print(f"Jami: {jami} so'm")
print(f"Chegirmadan keyin: {chegirma_bilan} so'm")
