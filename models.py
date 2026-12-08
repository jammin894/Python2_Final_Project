class Product:
    """Represents a convenience store product with encapsulated properties."""

    def __init__(self, name, category, price, quantity, db_id=None):
        self.db_id = db_id  # Stores SQLite Primary Key ID
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    # --- NAME PROPERTY ---
    @property
    def name(self):
        """Getter for name."""
        return self._name

    @name.setter
    def name(self, value):
        """Setter ensuring name is a non-empty string."""
        if not value or not str(value).strip():
            raise ValueError("Product name cannot be empty.")
        self._name = str(value).strip()

    # --- CATEGORY PROPERTY ---
    @property
    def category(self):
        """Getter for category."""
        return self._category

    @category.setter
    def category(self, value):
        """Setter ensuring category is provided."""
        self._category = str(value).strip() if value else "Uncategorized"

    # --- PRICE PROPERTY ---
    @property
    def price(self):
        """Getter for price."""
        return self._price

    @price.setter
    def price(self, value):
        """Setter enforcing a numeric price that is not negative."""
        try:
            val = float(value)
        except (ValueError, TypeError):
            raise ValueError("Price must be a numeric value.")

        if val < 0:
            raise ValueError("Price cannot be negative.")
        self._price = val

    # --- QUANTITY PROPERTY ---
    @property
    def quantity(self):
        """Getter for quantity."""
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        """Setter enforcing a whole number quantity that is not negative."""
        try:
            val = int(value)
        except (ValueError, TypeError):
            raise ValueError("Quantity must be a whole number.")

        if val < 0:
            raise ValueError("Quantity cannot be negative.")
        self._quantity = val

    # --- CLASS METHODS ---
    def restock(self, amount):
        """Adds the restocked amount to the current quantity."""
        self.quantity = self.quantity + amount

    def sell(self, amount):
        """Subtracts the sold amount from the current quantity if enough is in stock."""
        if amount > self.quantity:
            raise ValueError(f"Only {self.quantity} in stock.")
        self.quantity = self.quantity - amount

    def get_stock_value(self):
        """Calculates the total value of this product's stock."""
        return self.price * self.quantity

    def __str__(self):
        return (
            f"Name:        {self.name}\n"
            f"Category:    {self.category}\n"
            f"Price:       ${self.price:.2f}\n"
            f"Quantity:    {self.quantity}\n"
            f"Stock Value: ${self.get_stock_value():.2f}"
        )