"""도서관 콘솔 프로그램 실행 파일.
실행: python main.py
"""

from library import Book, NormalMember, VIPMember
from books import (
    books, members, recent, register_book, register_member,
    show_books, search_book, request_loan, return_loan,
    cancel_last_loan, show_waiting, show_statistics,
)


def main():
    while True:
        print("\n===== 도서관 관리 시스템 =====")
        print("1. 도서 등록")
        print("2. 전체 도서 조회")
        print("3. 제목 검색")
        print("4. 회원 등록")
        print("5. 대출 및 대기 등록")
        print("6. 반납")
        print("7. 마지막 대출 취소")
        print("8. 도서별 대기열")
        print("9. 최근 열람")
        print("10. 통계")
        print("0. 종료")

        choice = input("메뉴 선택: ").strip()

        if choice == "0":
            print("프로그램을 종료합니다.")
            break

        elif choice == "1":
            title = input("제목: ").strip()
            author = input("저자: ").strip()
            try:
                price = int(input("가격: ").strip())
            except ValueError:
                print("가격은 정수로 입력하세요.")
                continue
            if not title or not author or price < 0:
                print("제목과 저자를 입력하고 가격은 0 이상이어야 합니다.")
                continue

            if register_book(Book(title, author, price)):
                print("도서 등록 완료")

        elif choice == "2":
            print("\n[전체 도서]")
            show_books()
            print("\n[대출 가능 도서]")
            show_books(available_only=True)

        elif choice == "3":
            book = search_book(input("검색할 제목: "))
            if book is not None:
                status = "대출 가능" if book.available else "대출 중"
                print(f"{book} / {book.author} / {status}")

        elif choice == "4":
            name = input("회원 이름: ").strip()
            grade = input("회원 등급 (1: 일반, 2: VIP): ").strip()
            if not name:
                print("회원 이름을 입력하세요.")
                continue
            if grade == "1":
                member = NormalMember(name, [])
            elif grade == "2":
                member = VIPMember(name, [])
            else:
                print("회원 등급은 1 또는 2를 선택하세요.")
                continue

            if register_member(member):
                print(f"회원 등록 완료 (대출 한도: {member.get_limit()}권)")

        elif choice in ("5", "6"):
            name = input("회원 이름: ").strip()
            title = input("도서 제목: ").strip()
            member = members.get(name)
            book = books.get(title)
            if member is None:
                print("회원 없음")
                continue
            if book is None:
                print("도서 없음")
                continue

            if choice == "5":
                request_loan(member, book)
            else:
                return_loan(member, book)

        elif choice == "7":
            cancel_last_loan()

        elif choice == "8":
            title = input("도서 제목 (전체 조회: Enter): ").strip()
            show_waiting(title if title else None)

        elif choice == "9":
            recent.show()

        elif choice == "10":
            show_statistics()

        else:
            print("잘못된 메뉴입니다. 다시 선택하세요.")


if __name__ == "__main__":
    main()
