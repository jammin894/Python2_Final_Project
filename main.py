# This application manages a convenience store's product inventory stored in SQLite.
# It lets employees view, add, restock, and sell products and see a low stock report.
# Written by: Ben

import pandas as pd
from db import load_product_data, save_product_data
from models import Product
 
 
def select_product(product_list):
    """Lists products and returns the one the user selects, or None."""
    if not product_list:
        print("No products available. Please add a product first.")
        return None
 
    print("Available Products:")
    for idx, product in enumerate(product_list, 1):
        print(f"{idx}. {product.name} ({product.quantity} in stock)")
 
    choice = input("Select a product number: ").strip()
    try:
        idx = int(choice) - 1
        if not (0 <= idx < len(product_list)):
            print("Invalid selection.")
            return None
        return product_list[idx]
    except ValueError:
        print("Please enter a valid number.")
        return None
 
 
def get_amount(prompt):
    """Prompts for a whole number greater than 0, or returns None."""
    try:
        amount = int(input(prompt).strip())
    except ValueError:
        print("Please enter a whole number.")
        return None
 
    if amount <= 0:
        print("Amount must be greater than 0.")
        return None
    return amount
 
 
def view_products(product_list):
    """Displays all product details and the total inventory value."""
    print("\n--- All Products ---")
    if not product_list:
        print("No products found in the database.")
        return
 
    for product in product_list:
        print(f"\n{'='*40}")
        print(product)
    print(f"{'='*40}")
 
    total_value = sum(product.get_stock_value() for product in product_list)
    print(f"Total Products: {len(product_list)}")
    print(f"Total Inventory Value: ${total_value:.2f}\n")
 
 
def add_product(product_list):
    """Prompts for product details and appends a new Product instance."""
    print("\n--- Add a New Product ---")
    name = input("Enter Product Name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return
 
    for product in product_list:
        if product.name.lower() == name.lower():
            print(f"'{name}' is already in the inventory.")
            return
 
    category = input("Enter Category (e.g., Snacks, Drinks): ").strip()
    try:
        price = float(input("Enter Price (e.g., 1.99): ").strip())
        quantity = int(input("Enter Quantity: ").strip())
        new_product = Product(name, category, price, quantity)
    except ValueError:
        print("Invalid entry. Price and quantity must be numbers that are not negative.")
        return
 
    product_list.append(new_product)
    print(f"'{name}' added successfully!")
 
 
def restock_product(product_list):
    """Adds stock to a selected product."""
    print("\n--- Restock a Product ---")
    selected_product = select_product(product_list)
    if selected_product is None:
        return
 
    amount = get_amount("Enter amount to add: ")
    if amount is None:
        return
 
    selected_product.restock(amount)
    print(f"'{selected_product.name}' now has {selected_product.quantity} in stock.")
 
 
def sell_product(product_list):
    """Removes sold stock from a selected product and shows the sale total."""
    print("\n--- Sell a Product ---")
    selected_product = select_product(product_list)
    if selected_product is None:
        return
 
    amount = get_amount("Enter amount sold: ")
    if amount is None:
        return
 
    try:
        selected_product.sell(amount)
    except ValueError:
        print(f"Sale cancelled. Only {selected_product.quantity} in stock.")
        return
 
    sale_total = selected_product.price * amount
    print(f"Sold {amount} of '{selected_product.name}' for ${sale_total:.2f}.")
    print(f"{selected_product.quantity} left in stock.")
 
 
def low_stock_report(product_list):
    """Uses pandas to sort products by quantity and show the lowest stock items."""
    print("\n--- Low Stock Report ---")
    if not product_list:
        print("No products found in the database.")
        return
 
    product_data = [[product.name, product.category, product.quantity] for product in product_list]
    products = pd.DataFrame(product_data, columns=['Name', 'Category', 'Quantity'])
    products = products.sort_values('Quantity', ascending=True)
    print(products.head())
 
 
def main_menu():
    product_list = load_product_data()
    print(f"Loaded {len(product_list)} product(s) from database.")
 
    while True:
        print("\n--- Convenience Store Inventory Manager ---")
        print("1. View All Products")
        print("2. Add a New Product")
        print("3. Restock a Product")
        print("4. Sell a Product")
        print("5. Low Stock Report")
        print("6. Exit")
 
        choice = input("Select an option (1-6): ").strip()
 
        if choice == "1":
            view_products(product_list)
        elif choice == "2":
            add_product(product_list)
        elif choice == "3":
            restock_product(product_list)
        elif choice == "4":
            sell_product(product_list)
        elif choice == "5":
            low_stock_report(product_list)
        elif choice == "6":
            save_product_data(product_list)
            print("Inventory saved successfully. Goodbye!")
            break
        else:
            print("Invalid selection. Please choose options 1 through 6.")
 
 
if __name__ == "__main__":
    main_menu()