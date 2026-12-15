# 2. 은행 계좌 시스템

은행 계좌를 객체로 표현하고 입금, 출금, 잔액 조회 기능을 구현한 `BankAccount` 클래스

## 파일 구조

```
bank_account/
├── bankaccount.py   # BankAccount 클래스 정의
└── main.py          # 계좌 생성 및 실행
```

## 실행

```bash
python main.py
```

```txt
5000원 입금 완료
3000원 출금 완료
잔액이 부족합니다.

Kim 계좌 잔액: 12000원
Lee 계좌 잔액: 5000원
```

## 요구사항

- 각 계좌 객체는 독립적인 잔액을 가진다
- 출금액이 잔액을 초과하면 출금하지 않는다
- 0원 이하의 입출금 요청은 거부한다
- 잔액은 메서드를 통해 변경한다

---

## 배운 개념

### 객체마다 독립적인 값

- `account1`과 `account2`는 같은 클래스로 만들었지만 `self.balance`는 각자 따로 저장된다
- Kim 계좌에 입금해도 Lee 계좌 잔액은 그대로

### 기본값이 있는 매개변수 + 타입 힌트

```python
def __init__(self, owner: str, balance: int = 0) -> None:
```

- 타입 먼저, 기본값 나중
- `balance=0: int`는 문법 오류

### 메서드 안에서는 항상 `self.`

- 메서드 안에서 그냥 `balance`라고 쓰면 파이썬은 모른다
- `__init__`의 매개변수는 `__init__`이 끝나면 사라진다
- 객체에 저장한 값은 `self.balance`, 같은 객체의 메서드는 `self.get_balance()`

### 값 없는 `return` (조기 종료)

`return`이 하는 일은 두 가지다.

| 코드 | 함수 끝내기 | 값 돌려주기 |
|---|---|---|
| `return self.balance` | O | O |
| `return` | O | X (`None`) |

```python
def withdraw(self, amount: int) -> None:
    if amount <= 0:
        print("...")
        return          # 여기서 끝, 아래로 안 내려감
    if amount > self.balance:
        print("잔액이 부족합니다.")
        return
    self.balance -= amount
    print(f"{amount}원 출금 완료")
```

- 문제가 있으면 메시지만 출력하고 함수를 끝낸다
- `return`이 없으면 `if`가 끝난 뒤 다음 줄로 넘어가서 부족하다면서 출금까지 해 버린다
- 검사를 위에서부터 하나씩 → 통과하면 마지막에 실제 처리
- 이렇게 하면 `else`가 필요 없다

### `raise` vs `print` + `return`

- `raise ValueError(...)` → 프로그램이 그 자리에서 **멈춘다**
- `print(...)` + `return` → 메시지만 보여 주고 **계속 진행**된다
- 기대 출력에서 `잔액이 부족합니다.` 다음에도 `show_info()`가 실행되므로 `print` + `return`

### 조회 메서드 (getter)

```python
def get_balance(self) -> int:
    return self.balance
```

- 잔액을 **돌려주기만** 한다. 출력은 `show_info()`가 맡는다
- 잔액은 숫자이므로 반환 타입은 `int`

### 반환 타입 정리

| 메서드 | 돌려주는 값 | 반환 타입 |
|---|---|---|
| `deposit` | 없음 | `-> None` |
| `withdraw` | 없음 | `-> None` |
| `get_balance` | 잔액 | `-> int` |
| `show_info` | 없음 (출력만) | `-> None` |

### 작은 문법들

| 코드 | 의미 |
|---|---|
| `self.balance += amount` | `self.balance = self.balance + amount` |
| `self.balance -= amount` | `self.balance = self.balance - amount` |
| `f"{amount}원 입금 완료"` | 문자열 안에 변수 값 넣기 |
| `print()` | 빈 줄 하나 출력 |
| `amount <= 0` | 0 **이하** (0 포함). `< 0`이면 0원이 통과해 버린다 |

### 메서드 호출 방식

```python
BankAccount.show_info(account1)   # 동작은 하지만 잘 안 씀
account1.show_info()              # 보통 이렇게 쓴다
```

`객체.메서드()`로 부르면 파이썬이 알아서 객체를 `self`에 넣어 준다.

---

## 겪은 오류

### `AttributeError: 'tuple' object has no attribute 'owner'`

```python
accounts = [("Kim", 10000), ("Lee", 5000)]   # 튜플일 뿐, 객체가 아님
```

- 원인: 리스트에 `BankAccount` 객체가 아니라 **튜플**을 넣음
- 해결: `BankAccount("Kim", 10000)`처럼 클래스 이름으로 감싸서 객체를 만든다
- 확인법: `print(type(o))` → `<class 'bankaccount.BankAccount'>`가 나와야 정상

### `get_balance()` 앞에 `self.` 누락

- `{get_balance()}` → `NameError`
- 해결: `{self.get_balance()}`

### 기대 출력과 문구가 다름

- `5000 입금 완료!` ≠ `5000원 입금 완료`
- 과제는 출력이 정확히 같아야 하므로 `원`, `!`, 마침표까지 맞춘다
