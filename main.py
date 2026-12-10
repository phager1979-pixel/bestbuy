"""Benutzeroberfläche (Konsolenmenü) für den Best-Buy-Store."""

import products
import store


def format_price(amount):
    """Zeigt 2900.0 als 2900 an, 12.5 bleibt 12.5."""
    return int(amount) if float(amount).is_integer() else amount


def list_products(best_buy):
    """Listet alle aktiven Produkte im Store auf."""
    print("------")
    for index, product in enumerate(best_buy.get_all_products(), start=1):
        print(f"{index}. ", end="")
        product.show()
    print("------")


def show_total_amount(best_buy):
    """Zeigt die Gesamtzahl der Artikel im Store an."""
    print(f"Total of {best_buy.get_total_quantity()} items in store")


def make_order(best_buy):
    """Fragt Produkte und Mengen ab und führt die Bestellung aus."""
    available = best_buy.get_all_products()
    list_products(best_buy)
    print("When you want to finish order, enter empty text.")

    shopping_list = []
    while True:
        product_choice = input("Which product # do you want? ").strip()
        amount_choice = input("What amount do you want? ").strip()
        if not product_choice or not amount_choice:
            break
        try:
            index = int(product_choice) - 1
            if index < 0:
                raise IndexError
            product = available[index]
            amount = int(amount_choice)
        except (ValueError, IndexError):
            print("Error adding product!\n")
            continue
        shopping_list.append((product, amount))
        print("Product added to list!\n")

    if not shopping_list:
        return

    print("********")
    try:
        total = best_buy.order(shopping_list)
        print(f"Order made! Total payment: ${format_price(total)}")
    except (ValueError, products.ProductNotAvailableError) as error:
        print(f"Error while making order! {error}")


def start(best_buy):
    """Zeigt das Store-Menü an und führt die gewählte Aktion aus."""
    while True:
        print("\n   Store Menu")
        print("   ----------")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")
        try:
            choice = input("Please choose a number: ").strip()
        except EOFError:
            break

        if choice == "1":
            list_products(best_buy)
        elif choice == "2":
            show_total_amount(best_buy)
        elif choice == "3":
            try:
                make_order(best_buy)
            except EOFError:
                break
        elif choice == "4":
            break
        else:
            print("Error with your choice! Try again!")


def main():
    """Legt das Start-Inventar an und startet die Benutzeroberfläche."""
    # setup initial stock of inventory
    product_list = [products.Product("MacBook Air M2", price=1450, quantity=100),
                    products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
                    products.Product("Google Pixel 7", price=500, quantity=250)
                    ]
    best_buy = store.Store(product_list)
    start(best_buy)


if __name__ == "__main__":
    main()
