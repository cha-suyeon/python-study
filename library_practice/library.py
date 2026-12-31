"""도서관에 필요한 클래스와 자료구조 정의."""


class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price
        self.available = True

    def __str__(self):
        return f"{self.title} / {self.price}원"

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return self.title == other.title

    def __lt__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return self.price < other.price


class Member:
    def __init__(self, name, borrowed_books, borrow_limit=2):
        if type(borrowed_books) is not list:
            raise TypeError("List 객체를 넣어주세요")

        self.name = name
        # 회원마다 독립적인 리스트를 갖도록 복사 (Book 객체 자체는 공유)
        self.borrowed_books = borrowed_books.copy()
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
        # 실제 빌린 Book 객체를 반납해야 함 (같은 제목의 복제 객체 방지)
        for borrowed_book in self.borrowed_books:
            if borrowed_book is book:
                self.borrowed_books.remove(borrowed_book)
                borrowed_book.available = True
                return True

        return False


class NormalMember(Member):
    def __init__(self, name, borrowed_books, borrow_limit=2):
        super().__init__(name, borrowed_books, borrow_limit)

    def get_limit(self):
        return self.borrow_limit


class VIPMember(Member):
    def __init__(self, name, borrowed_books, borrow_limit=5):
        super().__init__(name, borrowed_books, borrow_limit)

    def get_limit(self):
        return self.borrow_limit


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


class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.items:
            return None
        return self.items.pop(0)

    def peek(self):
        if not self.items:
            return None
        return self.items[0]

    def is_empty(self):
        return not self.items

    def __len__(self):
        return len(self.items)


class RecentBooks:
    def __init__(self):
        self.items = []

    def access(self, book):
        # 중복 제거 후 가장 최근 검색 도서를 맨 앞에 삽입
        if book in self.items:
            self.items.remove(book)
        self.items.insert(0, book)

        # 최대 3권만 유지
        if len(self.items) > 3:
            self.items.pop()

    def show(self):
        if not self.items:
            print("최근 열람 없음")
            return
        print("최근 열람:", ", ".join(book.title for book in self.items))
