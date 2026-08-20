import csv


def show_product(products):
    for product in products:
        print(
            "商品名：",
            product["name"],
            "価格：",
            product["price"],
            "在庫数：",
            product["stock"],
        )


def show_low_stock(products):
    for product in products:
        if product["stock"] <= 5:
            print("商品名：", product["name"], "在庫数:", product["stock"])


def update_stock(products):
    found = False
    search = input("在庫を変更する商品名")
    for product in products:
        if product["name"] == search:
            found = True
            while True:
                try:
                    product["stock"] = int(input("新しい在庫数"))
                    print(
                        "在庫を変更した商品名：",
                        product["name"],
                        "新しい在庫数：",
                        product["stock"],
                    )
                    break
                except ValueError:
                    print("数字のみを入力してください")
    if found == False:
        print("その商品は登録されていません")


def add_product(products):
    while True:
        while True:
            try:
                yes = int(input("商品を登録しますか(0=いいえ,1=はい)"))
                if yes == 0 or yes == 1:
                    break
                else:
                    print("0または1で回答してください")
            except ValueError:
                print("数字のみを入力してください")
        if yes == 0:
            break
        elif yes == 1:
            print("登録を続けます")
            name = input("商品名を入力してください")

            while True:
                try:
                    price = int(input("価格を入力してください"))
                    break
                except ValueError:
                    print("数字のみを入力してください")

            while True:
                try:
                    stock = int(input("在庫数を入力してください"))
                    break
                except ValueError:
                    print("数字のみを入力してください")
            product = {"name": name, "price": price, "stock": stock}
            products.append(product)


def save_stock(products):
    with open("stock.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "price", "stock"])
        for product in products:
            writer.writerow([product["name"], product["price"], product["stock"]])


def load_stock():
    products = []
    with open("stock.csv", "r",encoding="utf-8") as file:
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
    print("===在庫管理システム===")
    print("1:商品登録")
    print("2:商品一覧")
    print("3:在庫不足商品")
    print("4:在庫変更")
    print("5:終了して保存")

    try:
        menu = int(input("番号を入力してください"))
        if menu == 1:
            print("商品登録")
            add_product(products)

        elif menu == 2:
            print("商品一覧")
            show_product(products)
        elif menu == 3:
            print("===在庫不足商品===")
            show_low_stock(products)

        elif menu == 4:
            print("在庫変更")
            update_stock(products)

        elif menu == 5:
            print("終了")
            save_stock(products)
            break

        else:
            print("1~5の数字のみを入力してください")
    except ValueError:
        print("数字のみを入力してください")
