"""
Console UI and main application loop.
"""

from __future__ import annotations
import sys #system
import os #clear screen

from Users import Customer, Admin, create_user_from_store, USERS
from Product import Inventory, build_default_inventory
from Shopping import Cart, CreditCardPayment, PaypalPayment

def clear_screen():
    """Clear terminal screen."""
    try:
        os.system('cls' if os.name == 'nt' else 'clear')
    except Exception:
        pass
    

def pause():
    """Wait for user to press Enter."""
    try:
        input("\nPress Enter to continue...")
    except Exception:
        pass


def input_int(prompt):
    """Get integer input with error handling."""
    try:
        return int(input(prompt).strip()) #prompt is the message , strip to delete any spaces
    except Exception:
        print("Invalid number.")
        pause()
        return -1


def login_flow():
    """Handle user login process."""
    clear_screen()
    print("Login")
    username = input("Username: ").strip()#strip to delete any spaces
    password = input("Password: ").strip()
    user = create_user_from_store(username)
    if not user or not user.login(password):
        print("Invalid credentials.")
        pause()
        return None, None
    role = "Admin" if isinstance(user, Admin) else "Customer"
    print(f"Welcome, {username} ({role})")
    return role, user


def customer_menu(customer, inventory):
    """Display customer menu options."""
    cart = Cart()
    while True:
        clear_screen()
        print("\nCustomer Menu")
        print("1. Browse Products")
        print("2. Add Product to Cart")
        print("3. View Cart")
        print("4. Checkout")
        print("5. Logout")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            customer.browse_products(inventory)
            pause()
        elif choice == "2":
            pid = input_int("Enter product ID to add to cart: ")
            if pid <= 0:
                print("ID must start from 1")
                pause()
                continue
            qty = input_int("Enter quantity: ")
            if qty < 0:
                pause()
                continue
            customer.add_to_cart(cart, inventory, pid, qty)
            pause()
        elif choice == "3":
            customer.view_cart(cart, inventory)
            pause()
        elif choice == "4":
            if not cart.items:
                print("Cart is empty.")
                pause()
                continue
            print("Choose payment method:")
            print("1. Credit Card")
            print("2. PayPal")
            p_choice = input("Choose: ").strip()
            if p_choice == "1":
                card = input("Card number (15-16 digits): ").strip()
                name = input("Card holder name: ").strip()
                cvv = input("CVV (3-4 digits): ").strip()
                payment = CreditCardPayment(card, name, cvv)
            elif p_choice == "2":
                email = input("PayPal email: ").strip()
                payment = PaypalPayment(email)
            else:
                print("Invalid option, try again")
                pause()
                continue
            customer.checkout(cart, payment, inventory)
            pause()
        elif choice == "9":
            role = "Customer"
            print("=== Secret Info ===")
            print(f"Role: {role}")
            print(f"Username: {customer.username}")
            print(f"Password: {customer.password}")
            items_count = sum(cart.items.values()) if cart.items else 0
            total = cart.calculate_total(inventory)
            print(f"Cart items count: {items_count}")
            print(f"Cart total: ${total}")
            print(f"Products available: {len(inventory.list_products())}")
            pause()
        elif choice == "5":
            print("Logging out...")
            break
        else:
            print("Invalid option, try again")
            pause()


def admin_menu(admin, inventory):
    """Display admin menu options."""
    while True:
        clear_screen()
        print("\nAdmin Menu")
        print("1. View Inventory")
        print("2. Add Product")
        print("3. Remove Product")
        print("4. Update Product")
        print("5. Logout")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            products = inventory.list_products()
            if not products:
                print("No products available.")
            else:
                print("Inventory:")
                for p in products:
                    print(p.display_info())
            pause()
        elif choice == "2":
            pid = input_int("Enter new product ID: ")
            if pid == -1:
                pause()
                continue
            name = input("Enter product name: ").strip()
            try:
                price = float(input("Enter price: ").strip())
            except Exception:
                print("Invalid price")
                pause()
                continue
            qty = input_int("Enter quantity: ")
            if qty == -1:
                pause()
                continue
            admin.add_product(inventory, pid, name, price, qty)
            print("Product added/updated.")
            pause()
        elif choice == "3":
            pid = input_int("Enter product ID to remove: ")
            if pid == -1:
                pause()
                continue
            if admin.remove_product(inventory, pid):
                print("Product removed.")
            else:
                print("Product not found.")
            pause()
        elif choice == "4":
            pid = input_int("Enter product ID to update: ")
            if pid == -1:
                pause()
                continue
            name = input("Enter new name (leave blank to keep): ").strip()
            price_str = input("Enter new price (leave blank to keep): ").strip()
            qty_str = input("Enter new quantity (leave blank to keep): ").strip()
            name_val = name if name else None
            price_val = None
            qty_val = None
            if price_str:
                try:
                    price_val = float(price_str)
                except Exception:
                    print("Invalid price")
                    pause()
                    continue
            if qty_str:
                try:
                    qty_val = int(qty_str)
                except Exception:
                    print("Invalid quantity")
                    pause()
                    continue
            if admin.update_product(inventory, pid, name=name_val, price=price_val, quantity=qty_val):
                print("Product updated.")
            else:
                print("Product not found.")
            pause()
        elif choice == "9":
            role = "Admin"
            print("=== Secret Info ===")
            print(f"Role: {role}")
            print(f"Username: {admin.username}")
            print(f"Password: {admin.password}")
            products = inventory.list_products()
            print(f"Products count: {len(products)}")
            total_value = sum(p.price * p.quantity for p in products)
            print(f"Total inventory value: ${total_value}")
            pause()
        elif choice == "5":
            print("Logging out...")
            break
        else:
            print("Invalid option, try again")
            pause()


def main():
    """Run the main application loop."""
    inventory = build_default_inventory()
    while True:
        clear_screen()
        print("\nWelcome to the Online Store")
        print("1. Login as Customer")
        print("2. Login as Admin")
        print("3. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1" or choice == "2":
            role, user = login_flow()
            if not user:
                continue
            if isinstance(user, Customer):
                customer_menu(user, inventory)
            elif isinstance(user, Admin):
                admin_menu(user, inventory)
        elif choice == "9":
            print("=== Secret Info ===")
            print("Known users:")
            for uname, data in USERS.items():
                print(f"- {uname} ({data.get('role')}): {data.get('password')}")
            products = inventory.list_products()
            print(f"Products count: {len(products)}")
            total_value = sum(p.price * p.quantity for p in products)
            print(f"Total inventory value: ${total_value}")
            pause()
        elif choice == "3":
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid option, try again")
            pause()


if __name__ == "__main__":
    main()