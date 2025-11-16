"""
User and role classes for the console store application.
"""

from __future__ import annotations
from abc import ABC, abstractmethod


class User(ABC):
    """Abstract base class for all users."""

    def __init__(self, username, password):
        """Initialize user with username and password."""
        self.username = username
        self.__password = password

    @property
    def password(self):
        """Get the current password."""
        return self.__password

    @password.setter
    def password(self, new_password):
        """Set new password after validation."""
        if not isinstance(new_password, str) or not new_password:
            raise ValueError("Password must be a non-empty string")
        self.__password = new_password

    @abstractmethod
    def login(self, password):
        """Validate login credentials."""
        raise NotImplementedError


class Customer(User):
    """Customer user with shopping functionality."""

    def login(self, password):
        """Check if password matches customer's password."""
        return self.password == password

    def browse_products(self, inventory):
        """Display all available products."""
        products = inventory.list_products()
        if not products:
            print("No products available.")
            return
        print("Available products:")
        for p in products:
            print(p.display_info())

    def add_to_cart(self, cart, inventory, product_id, quantity):
        """Add product to cart if stock allows."""
        cart.add_item(product_id, quantity, inventory)

    def view_cart(self, cart, inventory):
        """Show cart contents and total price."""
        if not cart.items:
            print("Your cart is empty.")
            return
        print("Your cart:")
        for pid, qty in cart.items.items():
            prod = inventory.get_product_by_id(pid)
            if prod:
                print(f"- {prod.name} x {qty} = ${prod.price * qty}")
        total = cart.calculate_total(inventory)
        print(f"Total: ${total}")

    def checkout(self, cart, payment, inventory):
        """Process payment and complete order."""
        total = cart.calculate_total(inventory)
        if total <= 0:
            print("Cart is empty. Nothing to checkout.")
            return False
        if payment.pay(total):
            for pid, qty in list(cart.items.items()): # items() to return id:value
                prod = inventory.get_product_by_id(pid)
                if prod:
                    prod.update_quantity(prod.quantity - qty)
            cart.items.clear()
            print("Payment successful. Order placed!")
            return True
        else:
            print("Payment failed. Please try again.")
            return False


class Admin(User):
    """Admin user with inventory management."""

    def login(self, password):
        """Check if password matches admin's password."""
        return self.password == password

    def add_product(self, inventory, product_id, name, price, quantity):
        """Add or update product in inventory."""
        inventory.add_product(product_id, name, price, quantity)

    def remove_product(self, inventory, product_id):
        """Remove product from inventory."""
        return inventory.remove_product(product_id)

    def update_product(self, inventory, product_id, name=None, price=None, quantity=None):
        """Update product details."""
        return inventory.update_product(product_id, name=name, price=price, quantity=quantity)


USERS = {
    "admin": {"password": "123", "role": "admin"},
    "Haithm": {"password": "123", "role": "admin"},
    "Riad": {"password": "123", "role": "customer"},
    "Abdu": {"password": "123", "role": "customer"},
    "Leith": {"password": "123", "role": "customer"},
}


def create_user_from_store(username):
    """Create user instance based on username."""
    data = USERS.get(username)
    if not data:
        return None
    role = data.get("role")
    pwd = data.get("password", "")
    if role == "admin":
        return Admin(username, pwd)
    elif role == "customer":
        return Customer(username, pwd)
    return None


__all__ = [
    "User",
    "Customer",
    "Admin",
    "USERS",
    "create_user_from_store",
]