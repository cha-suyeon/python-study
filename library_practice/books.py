"""도서관 관리 시스템: 저장소와 업무 로직.
클래스 정의는 library.py, 콘솔 메뉴는 main.py에 둔다.
"""

from library import Book, Member, NormalMember, VIPMember, Stack, Queue, RecentBooks


books = {}       # 제목 -> Book 객체 (기존 딕셔너리 구조 유지)
titles = set()   # 등록된 도서 제목 (set 연습)
members = {}     # 이름 -> Member 객체
waiting = {}     # 제목 -> Queue 객체
history = Stack()
recent = RecentBooks()


def register_book(book):
    if not isinstance(book, Book):
        print("책 객체만 등록할 수 있습니다.")
        return False

    if book.title in titles:
        print("이미 등록된 책입니다.")
        return False

    books[book.title] = book
    titles.add(book.title)
    # 책마다 별도의 빈 Queue 객체 생성
    waiting[book.title] = Queue()
    return True


def register_member(member):
    if not isinstance(member, Member):
        print("회원 객체만 등록할 수 있습니다.")
        return False

    if member.name in members:
        print("이미 등록된 회원입니다.")
        return False

    members[member.name] = member
    return True


def show_books(available_only=False):
    book_list = list(books.values())
    if available_only:
        book_list = [book for book in book_list if book.available]

    if not book_list:
        print("대출 가능한 도서 없음" if available_only else "등록 도서 없음")
        return

    for index, book in enumerate(book_list, start=1):
        # 도서 기본 정보는 tuple로 묶어 출력
        info = (book.title, book.author, book.price)
        status = "대출 가능" if book.available else "대출 중"
        print(f"{index}. {info[0]} / {info[1]} / {info[2]}원 / {status}")


def search_book(title):
    book = books.get(title.strip())
    if book is None:
        print("도서 없음")
        return None

    # 검색에 성공했을 때만 최근 목록 갱신
    recent.access(book)
    return book


def _is_registered(member, book):
    # 등록된 원본 객체인지 확인
    return (
        isinstance(member, Member)
        and isinstance(book, Book)
        and members.get(member.name) is member
        and books.get(book.title) is book
    )


def register_waiting(member, book):
    if not _is_registered(member, book):
        print("등록된 회원 또는 도서가 아닙니다.")
        return False

    if book.available:
        print("대출 가능한 책입니다. 바로 대출하세요.")
        return False

    if book in member.borrowed_books:
        print("이미 본인이 대출한 책입니다.")
        return False

    # 등록 시 만들어 둔 바로 그 Queue 객체
    queue = waiting[book.title]

    if member in queue.items:
        print("이미 대기 중인 회원입니다.")
        return False

    queue.enqueue(member)
    print(f"{member.name}님 대기 등록 완료 (현재 {len(queue)}명)")
    return True


def request_loan(member, book):
    """대출 성공 또는 대기 등록 성공 시 True, 실패 시 False."""
    if not _is_registered(member, book):
        print("등록된 회원 또는 도서가 아닙니다.")
        return False

    # 이미 대출 중이면 해당 책 대기열에 등록
    if not book.available:
        return register_waiting(member, book)

    if member.borrow(book):
        # 실제 대출에 성공했을 때만 기록 추가
        history.push((member, book))
        print(f"{member.name}님에게 {book.title} 대출 성공")
        return True

    print("대출 실패: 회원의 대출 한도를 확인하세요.")
    return False


def process_waiting(book, loan_history=history):
    """반납된 책을 대기 순서대로 배정. 성공 시 해당 회원, 없으면 None."""
    if not book.available:
        return None

    queue = waiting.get(book.title)
    if queue is None:
        return None

    while not queue.is_empty():
        member = queue.dequeue()

        if len(member.borrowed_books) >= member.get_limit():
            print(f"{member.name}님은 대출 한도 초과로 대기열에서 제외합니다.")
            continue

        if member.borrow(book):
            loan_history.push((member, book))
            print(f"{member.name}님에게 {book.title} 자동 대출 완료")
            return member

    return None


def return_loan(member, book):
    if not _is_registered(member, book):
        print("등록된 회원 또는 도서가 아닙니다.")
        return False

    if not member.return_book(book):
        print("반납 실패: 본인이 대출한 책이 아닙니다.")
        return False

    # 일반 반납한 대출은 더 이상 취소할 수 없음.
    # 해당 기록만 제거하고 나머지 순서는 유지한다.
    history.items[:] = [
        (saved_member, saved_book)
        for saved_member, saved_book in history.items
        if not (saved_member is member and saved_book is book)
    ]
    print(f"{member.name}님 {book.title} 반납 완료")

    # 반납 직후 해당 도서의 대기열 처리
    process_waiting(book)
    return True


def cancel_last_loan(history=history):
    if history.is_empty():
        print("취소할 대출 없음")
        return False

    member, book = history.pop()

    # 기존 Member.return_book()을 재사용
    if not member.return_book(book):
        # 잘못된 기록이 발견되어도 실패 시 기록을 잃지 않도록 복구
        history.push((member, book))
        print("대출 취소 실패")
        return False

    print(f"{member.name}님 {book.title} 최근 대출 취소 완료")
    process_waiting(book, history)
    return True


def show_waiting(title=None):
    if title is not None:
        title = title.strip()
        if title not in waiting:
            print("도서 없음")
            return
        selected = [(title, waiting[title])]
    else:
        selected = list(waiting.items())

    if not selected:
        print("등록 도서 없음")
        return

    for book_title, queue in selected:
        names = ", ".join(member.name for member in queue.items)
        print(f"{book_title}: {names if names else '대기자 없음'}")


def show_members():
    if not members:
        print("등록 회원 없음")
        return

    for name, member in members.items():
        if isinstance(member, VIPMember):
            grade = "VIP"
        elif isinstance(member, NormalMember):
            grade = "일반"
        else:
            grade = "회원"
        print(f"{name} / {grade} / {len(member.borrowed_books)}권"
              f" / 한도 {member.get_limit()}권")


def show_statistics():
    book_list = list(books.values())
    available_list = [book for book in book_list if book.available]
    total = len(book_list)
    available_count = len(available_list)
    borrowed_count = total - available_count
    price_sum = sum(book.price for book in book_list)

    print(f"전체 {total}권 / 대출 중 {borrowed_count}권 / 대출 가능 {available_count}권")
    print(f"가격 합계: {price_sum}원")

    if book_list:
        print(f"평균 가격: {round(price_sum / total, 2)}원")
        print(f"최저가: {min(book_list)}")
        print(f"최고가: {max(book_list)}")
    else:
        print("등록 도서 없음")
        print("평균 가격: 해당 없음 / 최저가: 해당 없음 / 최고가: 해당 없음")

    print("대출 가능 도서 존재:", any(book.available for book in book_list))
    print("전체 반납:", all(book.available for book in book_list))

    print("가격순 도서 목록:")
    for index, book in enumerate(sorted(book_list), start=1):
        print(f"{index}. {book}")

    print("회원 현황:")
    show_members()
