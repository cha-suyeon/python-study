from convenience import Product, Cart, Pos


if __name__ == "__main__":
    products = {
        1: Product(1, "삼각김밥", 1500),
        2: Product(2, "컵라면", 1800),
        3: Product(3, "생수", 1000),
        4: Product(4, "커피", 2000)
    }

    cart = Cart()
    pos = Pos(products, cart)
    pos.run()
