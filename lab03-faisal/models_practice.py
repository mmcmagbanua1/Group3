class Order:
    MAX_QUANTITY = 10

    def __init__(self, customer, item, quantity, price):
        self.customer = customer
        self.item = item
        self.quantity = quantity
        self.price = price

    def can_order(self):
        """Business rule: quantity must be 1 to 10."""
        return 1 <= self.quantity <= self.MAX_QUANTITY

    def total(self):
        if not self.can_order():
            raise ValueError(
                f"Quantity {self.quantity} is not allowed (max {self.MAX_QUANTITY})."
            )
        return self.quantity * self.price

    def __str__(self):
        return f"{self.customer} ordered {self.quantity} x {self.item} @ {self.price:.2f}"

    def to_dict(self):
        return {
            "customer": self.customer,
            "item": self.item,
            "quantity": self.quantity,
            "price": self.price,
        }


orders = [
    Order("Ana", "Notebook", 3, 45.00),
    Order("Ben", "Ballpen", 10, 12.50),
    Order("Cleo", "Backpack", 1, 650.00),
]

for o in orders:
    print(f"{o} | total = {o.total():.2f}")
    print(o.to_dict())

# Rule test
print("\n--- Rule test ---")
valid = Order("Dan", "Eraser", 5, 8.00)
print("Valid:", valid.can_order(), "-> total", valid.total())

invalid = Order("Eli", "Folder", 11, 15.00)
print("Invalid:", invalid.can_order())
try:
    invalid.total()
except ValueError as e:
    print("Error caught:", e)