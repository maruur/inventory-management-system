import csv


def show_product(products):
    for product in products:
        print(
            "Product Name:",
            product["name"],
            "Price:",
            product["price"],
            "Stock:",
            product["stock"],
        )


def show_low_stock(products):
    for product in products:
        if product["stock"] <= 5:
            print("Product Name:", product["name"], "Stock:", product["stock"])


def update_stock(products):
    found = False
    search = input("Enter the product name to update stock: ")

    for product in products:
        if product["name"] == search:
            found = True

            while True:
                try:
                    product["stock"] = int(input("Enter the new stock quantity: "))
                    print(
                        "Updated Product:",
                        product["name"],
                        "New Stock:",
                        product["stock"],
                    )
                    break
                except ValueError:
                    print("Please enter numbers only.")

    if found == False:
        print("This product is not registered.")


def add_product(products):
    while True:
        while True:
            try:
                yes = int(input("Would you like to add a product? (0=No, 1=Yes): "))

                if yes == 0 or yes == 1:
                    break
                else:
                    print("Please enter 0 or 1.")

            except ValueError:
                print("Please enter numbers only.")

        if yes == 0:
            break

        elif yes == 1:
            print("Continue product registration.")

            name = input("Enter product name: ")

            while True:
                try:
                    price = int(input("Enter price: "))
                    break
                except ValueError:
                    print("Please enter numbers only.")

            while True:
                try:
                    stock = int(input("Enter stock quantity: "))
                    break
                except ValueError:
                    print("Please enter numbers only.")

            product = {
                "name": name,
                "price": price,
                "stock": stock,
            }

            products.append(product)


def save_stock(products):
    with open("stock.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["name", "price", "stock"])

        for product in products:
            writer.writerow(
                [
                    product["name"],
                    product["price"],
                    product["stock"],
                ]
            )


def load_stock():
    products = []

    with open("stock.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file)

        next(reader)

        for product_past in reader:
            product = {
                "name": product_past[0],
                "price": int(product_past[1]),
                "stock": int(product_past[2]),
            }

            products.append(product)

    return products


try:
    products = load_stock()

except FileNotFoundError:
    products = []


while True:
    print("=== Inventory Management System ===")
    print("1: Add Product")
    print("2: Show Products")
    print("3: Show Low-Stock Products")
    print("4: Update Stock")
    print("5: Save and Exit")

    try:
        menu = int(input("Enter a menu number: "))

        if menu == 1:
            print("=== Add Product ===")
            add_product(products)

        elif menu == 2:
            print("=== Product List ===")
            show_product(products)

        elif menu == 3:
            print("=== Low-Stock Products ===")
            show_low_stock(products)

        elif menu == 4:
            print("=== Update Stock ===")
            update_stock(products)

        elif menu == 5:
            print("Saving data and exiting...")
            save_stock(products)
            break

        else:
            print("Please enter a number from 1 to 5.")

    except ValueError:
        print("Please enter numbers only.")
