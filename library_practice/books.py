"""
도서관 관리 시스템의 데이터 관리 및 업무 로직을 담당하는 모듈.

library.py에서 정의한 클래스와 자료구조를 활용하여
도서관의 주요 기능과 객체 간 상호작용을 관리한다.

주요 기능:
    - 도서 등록, 중복 검증, 목록 조회 및 검색
    - 일반 회원 및 VIP 회원 등록과 관리
    - 도서 대출, 반납 및 회원별 대출 한도 관리
    - Stack을 활용한 대출 기록 관리 및 최근 대출 취소 (LIFO)
    - Queue를 활용한 대출 대기열 관리 및 자동 대출 (FIFO)
    - 최근 열람 도서 관리 (MRU, 최대 3권)
    - 도서 및 회원 관련 통계 조회와 정렬

설계 원칙:
    - 객체 정의와 업무 로직의 책임 분리
    - 객체 참조를 활용한 데이터 및 상태의 일관성 유지
    - 기존 클래스와 메서드의 재사용
    - 자료구조별 특성을 활용한 효율적인 데이터 관리

관련 모듈:
    library.py: 클래스 및 자료구조 정의
    books.py: 데이터 관리 및 업무 로직
    test_library.py: 기능별 테스트 및 동작 검증

모든 데이터는 메모리에서 관리하며,
프로그램 종료 시 초기화된다.
"""


from library import Book, Member, NormalMember, VIPMember, Stack


books = {}
members = {}
history = Stack()


def register_book(book):
    if not isinstance(book, Book):
        print("책 객체만 등록할 수 있습니다.")
        return False

    if book.title in books:
        print("이미 등록된 책입니다.")
        return False

    books[book.title] = book

    return True
        

def register_member(member):
    if not isinstance(member, Member):
        print("회원 객체만 등록할 수 있습니다.")
        return

    if member.name in members:
        print("이미 등록된 회원입니다.")
        return
    
    members[member.name] = member

def cancel_last_loan(history):
    if history.is_empty():
        return False

    member, book = history.pop()

    return member.return_book(book)

