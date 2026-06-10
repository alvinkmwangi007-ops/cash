#!/usr/bin/env python3
class CashRegister:
    def __init__(self, discount=0):
        # Validate discount input
        if isinstance(discount, int) and 0 <= discount <= 100:
            self._discount = discount
        else:
            print("Not valid discount")
            self._discount = 0

        self.total = 0.0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        """Add item, update total, and record transaction."""
        transaction_amount = price * quantity
        self.items.append({"item": item, "price": price, "quantity": quantity})
        self.total += transaction_amount
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        """Apply discount to total if available."""
        if not self.previous_transactions:
            print("There is no discount to apply.")
            return

        if self._discount > 0:
            discount_amount = self.total * (self._discount / 100)
            self.total -= discount_amount
            # Remove last transaction from history
            self.previous_transactions.pop()
            return f"Discount applied: {self._discount}%"
        else:
            print("No discount to apply.")

    def void_last_transaction(self):
        """Void the last transaction."""
        if not self.previous_transactions:
            print("No transaction to void.")
            return

