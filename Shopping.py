"""
Shopping cart and payment implementations.
"""

from __future__ import annotations
from abc import ABC, abstractmethod


class Cart:
    """Shopping cart for user session."""

    def __init__(self):
        """Initialize empty cart."""
        self.items = {}

    def add_item(self, product_id, quantity, inventory):
        """Add product to cart if available."""
        if quantity <= 0:
            print("Quantity must be larger than 0")
            return
        prod = inventory.get_product_by_id(product_id)
        if not prod:
            print("Product not found")
            return
        if quantity > prod.quantity:
            print("Not enough stock available")
            return
        self.items[product_id] = self.items.get(product_id, 0) + quantity
        print("Item added to cart")

    def remove_item(self, product_id):
        """Remove product from cart."""
        if product_id in self.items:
            del self.items[product_id]
            print("Item removed from cart")
        else:
            print("Item not found in cart")

    def calculate_total(self, inventory):
        """Calculate total cart value."""
        total = 0.0
        for pid, qty in self.items.items(): #items() to return id : value
            prod = inventory.get_product_by_id(pid)
            if prod:
                total += prod.price * qty
        return total


class Payment(ABC):
    """Abstract payment strategy."""

    @abstractmethod
    def pay(self, amount):
        """Process payment for amount."""
        raise NotImplementedError


class CreditCardPayment(Payment):
    """Credit card payment handler."""

    def __init__(self, card_number, holder_name, cvv):
        """Initialize with card details."""
        self.card_number = card_number
        self.holder_name = holder_name
        self.cvv = cvv

    def pay(self, amount):
        """Process credit card payment."""
        if len(self.card_number) in (15, 16) and len(self.cvv) in (3, 4) and amount >= 0:
            print(f"Paid ${amount} with Credit Card ending {self.card_number[-4:]}")
            return True
        print("Credit card payment failed: invalid details")
        return False


class PaypalPayment(Payment):
    """PayPal payment handler."""

    def __init__(self, email):
        """Initialize with email address."""
        self.email = email

    def pay(self, amount):
        """Process PayPal payment."""
        if self.validate_email(self.email) and amount >= 0:
            print(f"Paid ${amount} via PayPal account {self.email}")
            return True
        print("PayPal payment failed: invalid email")
        return False

    @staticmethod
    def validate_email(email):
        """Basic email validation."""
        return "@" in email and "." in email


__all__ = [
    "Cart",
    "Payment",
    "CreditCardPayment",
    "PaypalPayment",
]