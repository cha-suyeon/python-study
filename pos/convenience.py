class Product:
    def __init__(self, id: int, name: str, price: int) -> None:
        self.id = id
        self.name = name
        self.price = price

    def show_info(self) -> None:
        print(self.id, self.name, self.price)


class Cart:
    def __init__(self):
        self.items = {}

    def select_item(self, product: Product, quantity: int):
        """
        선택한 상품과 수량을 장바구니에 담기
        """
        if quantity <= 0:
            print("수량은 1 이상이어야 합니다.")
            return

        if product.id in self.items:
            self.items[product.id][1] += quantity
        else:
            self.items[product.id] = [product, quantity]
        
    def remove_item(self, product_id: int):
        """
        장바구니에서 선택한 상품 제거
        """
        if product_id in self.items:
            del self.items[product_id]
        else:
            print("장바구니에 없는 상품입니다.")
    
    def get_total(self):
        """
        담긴 상품의 가격 x 수량을 모두 합산
        """

        total = 0

        for product, quantity in self.items.values():
            total += product.price * quantity


        return total

    def show_items(self):
        """
        현재 담긴 상품과 수량 출력
        """

        for product, quantity in self.items.values():
            print(f"{product.name} x {quantity} = {product.price * quantity}원")
        print()


class Pos:
    def __init__(self, products, cart):
        self.products = products
        self.cart = cart

    def add_product(self, product: str):
        """
        상품 번호, 이름, 가격을 받아 판매 목록에 등록
        """
        if product.id in self.products:
            print("이미 등록된 상품입니다.")
        else:
            self.products[product.id] = product
            print("{product}이(가) 등록되었습니다.")

    def remove_product(self, product_id):
        """
        상품 번호로 판매 목록에서 삭제
        """
        if productd_in in self.products:
            del self.products[product_id]
            print(f"{product_id}번의 상품이 삭제되었습니다.")
        else:
            print("없는 상품입니다.")

    def checkout(self):
        """
        장바구니 총액, 받은 금액, 거스름돈 처리
        """
        
        total = self.cart.get_total()

        if total == 0:
            print("장바구니에 상품을 담아주세요.")
            return

        print("\n==== 영수증 ====")
        self.cart.show_items()
        print(f"총액: {total}원")

        money = int(input("받은 금액: "))

        if money < total:
            print("결제 금액이 부족합니다.")
            return 

    def run(self):
        """
        메뉴를 보여주고 입력을 받아 해당 기능 실행
        """

        while True:
            print("\n====편의점 POS ====")

            for product in self.products.values():
                product.show_info()

            print("10. 결제")
            print("11. 재고 관리")
            print("-1. 장바구니 상품 삭제")
            print("0. 결제 종료")
            
            try:
                choice = int(input("상품 선택(번호를 입력하세요): "))

                if choice == 10:
                    if self.checkout():
                        break

                elif choice == 11:
                    print("\n====상품 관리====")
                    print("1. 상품 등록")
                    print("2. 상품 삭제")
                    print("0. 돌아 가기")

                    manage = int(input("메뉴 선택: "))

                    if manage == 1:
                        product_id = int(input("상품 번호: "))
                        name = input("상품 이름: ")
                        price = int(input("상품 가격: "))

                        if product_id <= 0 or price <= 0:
                            print("번호와 가격은 1 이상이어야 합니다.")
                        else:
                            product = Product(product_id, name, price)
                            self.add_product(product)

                    elif manage == 2:
                        product_id = int(input("삭제할 상품 번호: "))
                        self.remove_product(product_id)

                    elif manage == 0:
                        pass

                    else:
                        print("잘못된 메뉴 번호입니다.")

                elif choice == -1:
                    product_id = int(input("삭제할 상품(번호를 입력하세요): "))
                    self.cart.remove_item(product_id)

                elif choice in self.products:
                    product = self.products[choice]
                    quantity = int(input("수량 입력: "))
                    self.cart.select_item(product, quantity)

                elif choice == 0:
                    break

                else:
                    print("잘못된 상품 번호입니다.")

            except ValueError:
                print("숫자를 입력해주세요.")

