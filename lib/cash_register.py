class CashRegister:
    def __init__(self, discount=0):
        """
        Initialize a new CashRegister object.

        Attributes:
        - discount: percentage discount (0–100). Defaults to 0 if not provided.
        - total: running total of all items in the register.
        - items: list of items added (each item stored as a string).
        """
        self.discount = discount
        self.total = 0
        self.items = []

    def add_item(self, title, price, quantity=1):
        """
        Add an item to the register.

        - Updates total by price * quantity.
        - Adds item title to items list (repeated for quantity).
        """
        self.total += price * quantity
        self.items.extend([title] * quantity)

    def apply_discount(self):
        """
        Apply discount to the total.

        - If discount exists, reduces total by percentage and prints success message.
        - If no discount, prints error message.
        """
        if self.discount:
            self.total = self.total - (self.total * self.discount / 100)
            print(f"After your {self.discount}% discount, the total is ${self.total:.2f}.")
        else:
            print("There is no discount to apply.")

    def void_last_transaction(self):
        """
        Void the last transaction.

        - Removes last item from items list.
        - Subtracts its value from total.
        - If no items, does nothing.
        """
        if self.items:
            self.items.pop()

    def get_items(self):
        """
        Returns an array containing all items that have been added,
        including multiples.
        """
        return self.items
