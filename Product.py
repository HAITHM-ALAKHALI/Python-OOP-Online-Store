"""
Product and Inventory domain model for the console store.
"""

from __future__ import annotations


class Product:
    """Represents a single product."""

    total_products = 0

    def __init__(self, product_id, name, price, quantity):
        """Create product instance."""
        self.product_id = product_id
        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)
        Product.total_products += 1

    def display_info(self):
        """Return formatted product display string."""
        return f"#{self.product_id} - {self.name} | ${self.price} | Qty: {self.quantity}"

    def update_quantity(self, new_quantity):
        """Update stock quantity."""
        if new_quantity < 0:
            raise ValueError("Quantity cannot be negative")
        self.quantity = new_quantity

    @classmethod
    def get_total_products(cls):
        """Get total number of products created."""
        return cls.total_products

    @staticmethod
    def validate_price(price):
        """Check if price is valid."""
        return isinstance(price, (int, float)) and price >= 0


class Inventory:
    """Manages collection of products."""

    def __init__(self):
        """Initialize empty inventory."""
        self._products = []
        self._product_ids = set() # no repeating
        self.categories = ("Electronics", "Accessories", "Misc")

    def add_product(self, product_id, name, price, quantity):
        """Add new product or update existing one."""
        if product_id in self._product_ids:
            self.update_product(product_id, name=name, price=price, quantity=quantity)
            return
        if not Product.validate_price(price):
            raise ValueError("Invalid price")
        p = Product(product_id, name, price, quantity)
        self._products.append(p)
        self._product_ids.add(product_id)

    def remove_product(self, product_id):
        """Remove product by ID."""
        for i, p in enumerate(self._products): # enumerate to return the index
            if p.product_id == product_id:
                self._products.pop(i)
                self._product_ids.discard(product_id)
                return True
        return False

    def update_product(self, product_id, name=None, price=None, quantity=None):
        """Update existing product fields."""
        prod = self.get_product_by_id(product_id)
        if not prod:
            return False
        if name is not None:
            prod.name = name
        if price is not None:
            if not Product.validate_price(price):
                raise ValueError("Invalid price")
            prod.price = float(price)
        if quantity is not None:
            if quantity < 0:
                raise ValueError("Quantity cannot be negative")
            prod.quantity = int(quantity)
        return True

    def list_products(self):
        """Get copy of all products."""
        return list(self._products)

    def get_product_by_id(self, product_id):
        """Find product by ID."""
        for p in self._products:
            if p.product_id == product_id:
                return p
        return None

    def to_dict_list(self):
        """Convert inventory to list of dictionaries."""
        return [
            {"id": p.product_id, "name": p.name, "price": p.price, "quantity": p.quantity}
            for p in self._products
        ]


products_list = [
    {"id": 1, "name": "Laptop", "price": 1000, "quantity": 5},
    {"id": 2, "name": "Phone", "price": 500, "quantity": 10},
    {"id": 3, "name": "Headphones", "price": 50, "quantity": 20}
]


def build_default_inventory():
    """Create inventory with sample products."""
    inv = Inventory()
    for item in products_list:
        inv.add_product(item["id"], item["name"], item["price"], item["quantity"])
    return inv


__all__ = [
    "Product",
    "Inventory",
    "build_default_inventory",
    "products_list",
]