class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price
        self.available = True


class Member:
    def __init__(self, name, borrowed_books, borrow_limit=2):
        if type(borrowed_books) is not list:
            raise TypeError("List 객체를 넣어주세요")

        self.name = name
        self.borrowed_books = borrowed_books
        self.borrow_limit = borrow_limit

    def get_limit(self):
        return self.borrow_limit

    def borrow(self, book):
        # 대출 가능 여부 확인
        if not book.available:
            return False

        # 회원의 대출 한도 확인
        if len(self.borrowed_books) >= self.get_limit():
            return False
        
        # 중복 대출 확인
        if book in self.borrowed_books:
            return False

        # 대출 목록에 Book 객체 추가
        self.borrowed_books.append(book)
        
        # 도서 상태 변경
        book.available = False

        return True

    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)

            book.available = True

            return True

        return False


class NormalMember(Member):
    def __init__(self, name, borrowed_books, borrow_limit=2):
        self.name = name
        self.borrowed_books = borrowed_books
        self.borrow_limit = borrow_limit


class VIPMember(Member):
    def __init__(self, name, borrowed_books, borrow_limit=5):
        self.name = name
        self.borrowed_books = borrowed_books
        self.borrow_limit = borrow_limit


class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.items:
            return None

        return self.items.pop()

    def peek(self):
        if not self.items:
            return None

        return self.items[-1]

    def is_empty(self):
        return not self.items

    def __len__(self):
        return len(self.items)


if __name__ == "__main__":

    # ========================================
    # TEST 1. 회원 대출 및 반납 테스트
    # ========================================

    print("===== TEST 1. 대출 및 반납 =====")

    python_book = Book("Python", "Guido", 25000)

    alice = NormalMember("Alice", [])
    bob = VIPMember("Bob", [])

    print("Alice 대출 한도:", alice.get_limit())
    print("Bob 대출 한도:", bob.get_limit())

    print("초기 상태:", python_book.available)
    print("Alice 대출:", alice.borrow(python_book))
    print("도서 상태:", python_book.available)
    print("Bob 대출:", bob.borrow(python_book))
    print("Bob 반납:", bob.return_book(python_book))
    print("Alice 반납:", alice.return_book(python_book))
    print("도서 상태:", python_book.available)
    print("Bob 대출:", bob.borrow(python_book))

    # ========================================
    # TEST 2. Stack 기본 기능 테스트
    # ========================================

    print("\n===== TEST 2. Stack =====")

    stack = Stack()

    stack.push("A")
    stack.push("B")
    stack.push("C")

    print("현재 Stack:", stack.items)
    print("원소 개수:", len(stack))

    print(stack.pop())       # C
    print(stack.peek())      # B
    print(stack.pop())       # B
    print(stack.pop())       # A
    print(stack.pop())       # None
    print(stack.is_empty())  # True

    # ========================================
    # TEST 3. Stack을 활용한 대출 기록
    # ========================================

    print("\n===== TEST 3. 대출 기록 =====")

    history = Stack()

    # 테스트용 도서 및 회원 객체 새로 생성
    python_book = Book("Python", "Guido", 25000)
    linux_book = Book("Linux", "Linus", 30000)
    cpp_book = Book("C++", "Bjarne", 35000)

    alice = NormalMember("Alice", [])
    bob = VIPMember("Bob", [])

    # 대출에 성공한 경우에만 기록 저장
    if alice.borrow(python_book):
        history.push((alice, python_book))

    if bob.borrow(linux_book):
        history.push((bob, linux_book))

    if alice.borrow(cpp_book):
        history.push((alice, cpp_book))

    print("전체 대출 기록:", len(history))

    # 가장 최근 대출 기록 확인
    member, book = history.peek()

    print("최근 대출 회원:", member.name)
    print("최근 대출 도서:", book.title)

    # 전체 대출 기록 출력
    for member, book in history.items:
        print(member.name, "-", book.title)


    # TEST 4. 최근 대출 취소
    print("\n===== TEST 4. 대출 취소 =====")

    print("취소 전 기록:", len(history))
    print("취소 전 도서 상태:", cpp_book.available)

    print("대출 취소:", cancel_last_loan(history))

    print("취소 후 기록:", len(history))
    print("취소 후 도서 상태:", cpp_book.available)

    print("Alice의 대출 목록:",
          [book.title for book in alice.borrowed_books])


