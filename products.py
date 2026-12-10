"""Definiert die Klasse Product für den Best-Buy-Store."""

class ProductNotAvailableError(Exception):
    """Wird ausgelöst, wenn ein deaktiviertes Produkt gekauft werden soll."""


class Product:
    """Repräsentiert einen Produkttyp im Store (z. B. MacBook Air M2)."""

    def __init__(self, name, price, quantity):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Product name must not be empty.")
        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError("Price must be a non-negative number.")
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be a non-negative integer.")

        self.name = name
        self.price = price
        self.quantity = quantity
        self.active = True

    def get_quantity(self) -> int:
        """Gibt die aktuelle Lagermenge zurück."""
        return self.quantity

    def set_quantity(self, quantity):
        """Setzt die Lagermenge; bei 0 wird das Produkt deaktiviert."""
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be a non-negative integer.")
        self.quantity = quantity
        if self.quantity == 0:
            self.deactivate()

    def is_active(self) -> bool:
        """Gibt True zurück, wenn das Produkt aktiv ist."""
        return self.active

    def activate(self):
        """Aktiviert das Produkt."""
        self.active = True

    def deactivate(self):
        """Deaktiviert das Produkt."""
        self.active = False

    def show(self):
        """Gibt das Produkt auf der Konsole aus."""
        print(f"{self.name}, Price: ${self.price}, Quantity: {self.quantity}")

    def buy(self, quantity) -> float:
        """Kauft die angegebene Menge und gibt den Gesamtpreis zurück."""
        if not self.active:
            raise ProductNotAvailableError(f"{self.name} is not available.")
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity to buy must be a positive integer.")
        if quantity > self.quantity:
            raise ValueError(f"Not enough {self.name} in stock "
                             f"(available: {self.quantity}).")

        self.set_quantity(self.quantity - quantity)
        return float(self.price * quantity)


def main():
    """Testet die Klasse Product."""
    bose = Product("Bose QuietComfort Earbuds", price=250, quantity=500)
    mac = Product("MacBook Air M2", price=1450, quantity=100)

    print(bose.buy(50))
    print(mac.buy(100))
    print(mac.is_active())

    bose.show()
    mac.show()

    bose.set_quantity(1000)
    bose.show()


if __name__ == "__main__":
    main()
