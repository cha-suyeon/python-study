class BankAccount:
    def __init__(self, owner: str, balance: int = 0) -> None:
        self.owner = owner
        self.balance = balance

    def deposit(self, amount) -> int:
        self.balance = self.balance + amount
        print(f"{amount} 입금 완료!")

    def withdraw(self, amount) -> int:
        if amount < 0:
            print("출력할 돈을 다시 입력해주세요.")
            return 
        if self.balance - amount < 0:
            print("잔액이 부족합니다.")
            return
        self.balance -= amount
        print(f"{amount} 출금 완료!")

    def get_balance(self) -> str:
        return self.balance      

    def show_info(self) -> None:
        print(f"{self.owner} 계좌 잔액: {self.get_balance()}")



