# AI (Claude) was used to generate the sample product test data in SAMPLE_PRODUCTS.

import sqlite3
from models import Product

DB_NAME = "Final.db"

SAMPLE_PRODUCTS = [
    ("Potato Chips", "Snacks", 1.99, 24),
    ("Pretzels", "Snacks", 2.49, 3),
    ("Beef Jerky", "Snacks", 6.99, 12),
    ("Candy Bar", "Candy", 1.49, 40),
    ("Gummy Bears", "Candy", 1.79, 2),
    ("Bubble Gum", "Candy", 0.99, 30),
    ("Cola", "Drinks", 2.29, 36),
    ("Bottled Water", "Drinks", 1.49, 48),
    ("Energy Drink", "Drinks", 3.49, 4),
    ("Iced Tea", "Drinks", 2.19, 18),
    ("Coffee", "Hot Drinks", 1.99, 15),
    ("Hot Chocolate", "Hot Drinks", 1.79, 1),
    ("Milk", "Dairy", 3.99, 8),
    ("String Cheese", "Dairy", 0.89, 20),
    ("Bread", "Grocery", 2.99, 6),
    ("Peanut Butter", "Grocery", 4.49, 5),
    ("Ice Cream Bar", "Frozen", 2.49, 14),
    ("Frozen Pizza", "Frozen", 6.49, 3),
    ("Lighter", "Household", 1.99, 25),
    ("Paper Towels", "Household", 3.49, 7),
]


def get_connection():
    """Establishes and returns a connection to the SQLite database."""
    conn = sqlite3.connect(DB_NAME)
    return conn


def init_db():
    """Creates the products table if it does not already exist."""
    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                category TEXT NOT NULL,
                price REAL NOT NULL,
                quantity INTEGER NOT NULL
            );
        """)

        # Fill the table with sample products only if it is empty
        cursor.execute("""
            SELECT * FROM products;
        """)
        if not cursor.fetchall():
            for name, category, price, quantity in SAMPLE_PRODUCTS:
                cursor.execute("""
                    INSERT INTO products (name, category, price, quantity)
                    VALUES (?, ?, ?, ?);
                """, (name, category, price, quantity))

        conn.commit()


def load_product_data():
    """Fetches all products from SQLite."""
    init_db()
    product_list = []

    with get_connection() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM products;
        """)
        product_rows = cursor.fetchall()

        for row in product_rows:
            product_id, name, category, price, quantity = row

            
            product = Product(
                name=name,
                category=category,
                price=price,
                quantity=quantity,
                db_id=product_id
            )
            product_list.append(product)

    return product_list


def save_product_data(product_list):
    """Persists products into SQLite using INSERT and UPDATE statements."""
    with get_connection() as conn:
        cursor = conn.cursor()

        for product in product_list:
            if product.db_id is None:
                cursor.execute("""
                    INSERT INTO products (name, category, price, quantity)
                    VALUES (?, ?, ?, ?);
                """, (product.name, product.category, product.price, product.quantity))

                product.db_id = cursor.lastrowid
            else:
                cursor.execute("""
                    UPDATE products
                    SET name = ?, category = ?, price = ?, quantity = ?
                    WHERE id = ?;
                """, (product.name, product.category, product.price, product.quantity, product.db_id))

        conn.commit()