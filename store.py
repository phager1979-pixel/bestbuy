"""Definiert die Klasse Store, die mehrere Produkte verwaltet."""

from typing import List

import products


class Store:
    """Enthält mehrere Produkte (Komposition, "has-a"-Beziehung)."""

    def __init__(self, product_list=None):
        self.products = list(product_list) if product_list else []

    def add_product(self, product):
        """Fügt dem Store ein Produkt hinzu."""
        if not isinstance(product, products.Product):
            raise TypeError("Only Product instances can be added.")
        self.products.append(product)

    def remove_product(self, product):
        """Entfernt ein Produkt aus dem Store."""
        if product not in self.products:
            raise ValueError(f"{product.name} is not in the store.")
        self.products.remove(product)

    def get_total_quantity(self) -> int:
        """Gibt die Gesamtzahl aller Artikel im Store zurück."""
        return sum(product.get_quantity() for product in self.products)

    def get_all_products(self) -> List[products.Product]:
        """Gibt alle aktiven Produkte zurück."""
        return [product for product in self.products if product.is_active()]

    def order(self, shopping_list) -> float:
        """Kauft eine Liste von (Produkt, Menge)-Tupeln und gibt den Gesamtpreis zurück."""
        # Erst alles prüfen, damit bei einem Fehler nichts halb gekauft wird
        needed = {}
        for product, quantity in shopping_list:
            if product not in self.products:
                raise ValueError(f"{product.name} is not sold in this store.")
            if not product.is_active():
                raise ValueError(f"{product.name} is not available.")
            if not isinstance(quantity, int) or quantity <= 0:
                raise ValueError("Quantity must be a positive integer.")
            needed[product] = needed.get(product, 0) + quantity

        for product, quantity in needed.items():
            if quantity > product.get_quantity():
                raise ValueError(f"Not enough {product.name} in stock "
                                 f"(available: {product.get_quantity()}).")

        total_price = 0.0
        for product, quantity in shopping_list:
            total_price += product.buy(quantity)
        return total_price


def main():
    """Testet die Klasse Store."""
    product_list = [products.Product("MacBook Air M2", price=1450, quantity=100),
                    products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
                    products.Product("Google Pixel 7", price=500, quantity=250),
                    ]

    best_buy = Store(product_list)
    products_in_store = best_buy.get_all_products()
    print(best_buy.get_total_quantity())
    print(best_buy.order([(products_in_store[0], 1), (products_in_store[1], 2)]))


if __name__ == "__main__":
    main()
