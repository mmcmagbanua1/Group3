class Order:
    MAX_QUANTITY = 10  # business rule: 1 to 10 items per order

    def __init__(self, customer, item, quantity, price):
        self.customer = customer
        self.item = item
        self.quantity = quantity
        self.price = price

    def total(self):
        return self.quantity * self.price

    def can_order(self):
        return 1 <= self.quantity <= self.MAX_QUANTITY

    def __str__(self):
        return (f"{self.customer}: {self.quantity} x {self.item} "
                f"= PHP {self.total():.2f}")

    def to_dict(self):
        return {
            "customer": self.customer,
            "item": self.item,
            "quantity": self.quantity,
            "price": self.price,
            "total": self.total(),
        }


# Challenge: inheritance
class RushOrder(Order):
    RUSH_FEE = 50

    def total(self):
        return super().total() + self.RUSH_FEE


orders = [
    Order("Ana", "Milk Tea", 2, 90),
    Order("Ben", "Burger", 5, 75),
    Order("Carla", "Fries", 10, 50),
]

print("--- All orders ---")
for order in orders:
    print(f"Order -> {order}")
    print(order.to_dict())

print("\n--- Rule test ---")
valid = Order("Dan", "Pizza", 3, 150)
invalid = Order("Ella", "Pizza", 11, 150)

for order in [valid, invalid]:
    result = "ACCEPTED" if order.can_order() else "REFUSED"
    print(f"{order.customer}, quantity {order.quantity}: {result}")

print("\n--- Challenge: rush order ---")
rush = RushOrder("Finn", "Burger", 2, 75)
print(f"{rush} (includes PHP {RushOrder.RUSH_FEE} rush fee)")
