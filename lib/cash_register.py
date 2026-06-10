class CashRegister:
    def __init__(self, discount=0):
        """
        Initialize a new CashRegister object.

        Attributes:
        - discount: percentage discount (0–100). Defaults to 0 if not provided.
        - total: running total of all items in the register.
        - items: list of items added (each item stored as a dict).
        - previous_transactions: list of transaction history for voiding/discounting.
        """

        # Validate discount input: must be an integer between 0 and 100
        if isinstance(discount, int) and 0 <= discount <= 100:
            self._discount = discount
        else:
            print("Not valid discount")
            self._discount = 0

        # Initialize totals and storage
        self.total = 0.0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        """Property getter for discount."""
        return self._discount

    @discount.setter
    def discount(self, value):
        """
        Property setter for discount.
        Ensures discount is an integer between 0–100.
        Prints error message if invalid.
        """
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        """
        Add an item to the register.

        - Updates total by price * quantity.
        - Adds item details to items list.
        - Records transaction in previous_transactions.
        """
        transaction_amount = price * quantity
        self.items.append({"item": item, "price": price, "quantity": quantity})
        self.total += transaction_amount
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        """
        Apply discount to the total.

        - If discount exists, reduces total by percentage.
        - Removes last transaction from previous_transactions.
        - Updates items list accordingly.
        - If no transactions, prints message.
        """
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
        """
        Void the last transaction.

        - Removes last transaction from previous_transactions.
        - Subtracts its value from total.
        - Removes last item from items list.
        """
        if not self.previous_transactions:
            print("No transaction to void.")
            return

        last_transaction = self.previous_transactions.pop()
        self.total -= last_transaction["price"] * last_transaction["quantity"]

        # Remove last item from items list
        if self.items:
            self.items.pop()
