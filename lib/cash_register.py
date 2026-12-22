#!/usr/bin/env python3

class CashRegister:
  """A cash register for an e-commerce checkout."""

  def __init__(self, discount=0):
    self._discount = 0  # fallback if the given discount is invalid
    self.discount = discount
    self.total = 0
    self.items = []
    self.previous_transactions = []

  @property
  def discount(self):
    """Percentage taken off the total, from 0 to 100."""
    return self._discount

  @discount.setter
  def discount(self, value):
    if type(value) is int and 0 <= value <= 100:
      self._discount = value
    else:
      print("Not valid discount")

  def add_item(self, item, price, quantity=1):
    """Ring up `quantity` units of `item` at `price` each."""
    # Round to cents to avoid floating-point errors
    self.total = round(self.total + price * quantity, 2)
    self.items.extend([item] * quantity)
    self.previous_transactions.append(
      {"item": item, "price": price, "quantity": quantity}
    )

  def apply_discount(self):
    """Take the discount off the total and drop the last transaction record."""
    if not self.discount or not self.previous_transactions:
      print("There is no discount to apply.")
      return

    rate = 1 - self.discount / 100
    self.total = round(self.total * rate, 2)
    # The last record is removed, but its items stay in the sale
    self.previous_transactions.pop()
    # Discount earlier prices too, so voiding them later refunds what was charged
    for transaction in self.previous_transactions:
      transaction["price"] *= rate

    # Show whole amounts without ".00"
    amount = f"{self.total:.2f}"
    if amount.endswith(".00"):
      amount = amount[:-3]
    print(f"After the discount, the total comes to ${amount}.")

  def void_last_transaction(self):
    """Undo the most recent transaction still on record."""
    if not self.previous_transactions:
      print("There is no transaction to void.")
      return

    last = self.previous_transactions.pop()
    self.total = round(self.total - last["price"] * last["quantity"], 2)
    # Remove the newest matching entries from the items list
    for _ in range(last["quantity"]):
      index = len(self.items) - 1 - self.items[::-1].index(last["item"])
      del self.items[index]
