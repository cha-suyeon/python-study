from bankaccount import BankAccount


def main():
    account1 = BankAccount("Kim", 10000)
    account2 = BankAccount("Lee", 5000)

    account1.deposit(5000)
    account1.withdraw(3000)
    account1.withdraw(20000)

    print()

    account1.show_info()
    account2.show_info()


if __name__ == "__main__":
    main()
