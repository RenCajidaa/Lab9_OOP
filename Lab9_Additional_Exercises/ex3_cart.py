class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock


class ShoppingCart:
    def __init__(self, catalog):
        self.catalog = catalog
        self.items = {}

    def add(self, number, qty):
        if number < 1 or number > len(self.catalog):
            return "Error: invalid product selection."
        if qty < 1:
            return "Error: quantity must be at least 1."
        product = self.catalog[number - 1]
        in_cart = self.items.get(product.name, 0)
        if in_cart + qty > product.stock:
            return f"Error: only {product.stock - in_cart} more '{product.name}' in stock."
        self.items[product.name] = in_cart + qty
        return f"Added {qty} x {product.name}."

    def remove(self, number, qty):
        if number < 1 or number > len(self.catalog):
            return "Error: invalid product selection."
        product = self.catalog[number - 1]
        in_cart = self.items.get(product.name, 0)
        if in_cart == 0:
            return f"Error: '{product.name}' is not in the cart."
        if qty < 1 or qty > in_cart:
            return f"Error: you only have {in_cart} in the cart."
        if qty == in_cart:
            del self.items[product.name]
        else:
            self.items[product.name] = in_cart - qty
        return f"Removed {qty} x {product.name}."

    def total(self):
        price = {p.name: p.price for p in self.catalog}
        return sum(price[n] * q for n, q in self.items.items())

    def show(self):
        print("\n--- Cart ---")
        if not self.items:
            print("(empty)")
        price = {p.name: p.price for p in self.catalog}
        for name, qty in self.items.items():
            print(f"{name} x{qty} = {price[name] * qty:,.2f}")
        print(f"Total: {self.total():,.2f}")


def ask_int(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        return -1


def main():
    catalog = [Product("Keyboard", 850.00, 5), Product("Mouse", 450.00, 3),
               Product("Monitor", 6500.00, 2), Product("USB Cable", 120.00, 10)]
    cart = ShoppingCart(catalog)
    while True:
        print("\nProducts:")
        for i, p in enumerate(catalog, 1):
            print(f"{i}. {p.name} - {p.price:,.2f} (stock: {p.stock})")
        print("A. Add  R. Remove  V. View cart  C. Checkout")
        choice = input("Choose: ").strip().upper()
        if choice == "A":
            print(cart.add(ask_int("Product number: "), ask_int("Quantity: ")))
        elif choice == "R":
            print(cart.remove(ask_int("Product number: "), ask_int("Quantity: ")))
        elif choice == "V":
            cart.show()
        elif choice == "C":
            cart.show()
            print("Checkout complete.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()