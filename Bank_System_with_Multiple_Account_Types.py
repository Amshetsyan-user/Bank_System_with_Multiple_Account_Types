from datetime import datetime


class BankAccount:
    bank_name = "Python Bank"
    total_accounts = 0
    interest_rate = 0.05

    def __init__(self, owner, account_number, balance=0):

        if not self.validate_amount(balance):
            raise ValueError("Invalid balance")

        self._owner = owner
        self._account_number = account_number
        self._balance = balance
        self._history = []

        BankAccount.total_accounts += 1

    @staticmethod
    def validate_amount(amount):
        return amount >= 0

    @classmethod
    def change_interest_rate(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate

    @property
    def balance(self):
        return self._balance

    @property
    def account_number(self):
        return self._account_number

    def deposit(self, amount):

        if not self.validate_amount(amount):
            print("Invalid amount")
            return

        self._balance += amount

        self._history.append(
            f"Deposit: {amount} "
            f"({datetime.now().strftime('%Y-%m-%d')})"
        )

    def withdraw(self, amount):

        if not self.validate_amount(amount):
            print("Invalid amount")
            return

        if amount > self._balance:
            print("Insufficient funds")
            return

        self._balance -= amount

        self._history.append(
            f"Withdraw: {amount} "
            f"({datetime.now().strftime('%Y-%m-%d')})"
        )

    def show_history(self):

        if not self._history:
            print("No transactions.")
            return

        for item in self._history:
            print(item)

    def __str__(self):
        return (
            f"{self.__class__.__name__}"
            f" | Owner: {self._owner}"
            f" | Account: {self._account_number}"
            f" | Balance: {self._balance}"
        )

    def __repr__(self):
        return (
            f"{self.__class__.__name__}"
            f"('{self._owner}', "
            f"'{self._account_number}', "
            f"{self._balance})"
        )


class SavingsAccount(BankAccount):

    MIN_BALANCE = 100

    def apply_interest(self):

        interest = self.balance * BankAccount.interest_rate

        self._balance += interest

        self._history.append(
            f"Interest Added: {interest}"
        )

    def withdraw(self, amount):

        if amount > self.balance:
            print("Insufficient funds")
            return

        if self.balance - amount < self.MIN_BALANCE:
            print(
                f"Minimum balance "
                f"{self.MIN_BALANCE} required"
            )
            return

        self._balance -= amount

        self._history.append(
            f"Withdraw: {amount}"
        )


class CheckingAccount(BankAccount):

    OVERDRAFT_FEE = 10

    def withdraw(self, amount):

        if not self.validate_amount(amount):
            print("Invalid amount")
            return

        if amount > self.balance:

            self._balance -= (
                amount + self.OVERDRAFT_FEE
            )

            self._history.append(
                f"Overdraft Withdraw: {amount}"
                f" Fee: {self.OVERDRAFT_FEE}"
            )

            return

        self._balance -= amount

        self._history.append(
            f"Withdraw: {amount}"
        )


class LoanAccount(BankAccount):

    def __init__(
        self,
        owner,
        account_number,
        loan_amount
    ):
        super().__init__(
            owner,
            account_number,
            0
        )

        self.loan_amount = loan_amount

    def pay_loan(self, amount):

        if amount <= 0:
            print("Invalid amount")
            return

        self.loan_amount -= amount

        if self.loan_amount < 0:
            self.loan_amount = 0

        self._history.append(
            f"Loan Payment: {amount}"
        )

    def __str__(self):
        return (
            f"LoanAccount | Owner: {self._owner}"
            f" | Loan Remaining: {self.loan_amount}"
        )


class Bank:

    def __init__(self):
        self.accounts = []

    def add_account(self, account):

        if self.find_account(
                account.account_number):
            print(
                "Account already exists."
            )
            return

        self.accounts.append(account)

    def find_account(
        self,
        account_number
    ):

        for account in self.accounts:

            if (
                account.account_number
                == account_number
            ):
                return account

        return None

    def transfer(
        self,
        from_acc,
        to_acc,
        amount
    ):

        sender = self.find_account(
            from_acc
        )

        receiver = self.find_account(
            to_acc
        )

        if not sender:
            print("Sender not found")
            return

        if not receiver:
            print("Receiver not found")
            return

        if sender.balance < amount:
            print(
                "Not enough money."
            )
            return

        sender.withdraw(amount)
        receiver.deposit(amount)

        print(
            "Transfer completed."
        )

    def total_balance(self):

        total = 0

        for account in self.accounts:

            total += account.balance

        return total

    def show_accounts(self):

        if not self.accounts:
            print(
                "No accounts found."
            )
            return

        for account in self.accounts:
            print(account)


bank = Bank()

while True:

    print("\n=== BANK MENU ===")
    print("1. Create Savings")
    print("2. Create Checking")
    print("3. Create Loan")
    print("4. Deposit")
    print("5. Withdraw")
    print("6. Transfer")
    print("7. Show Accounts")
    print("8. Apply Interest")
    print("9. Statistics")
    print("10. History")
    print("11. Change Interest Rate")
    print("0. Exit")

    choice = input("Choose: ")

    try:

        if choice == "1":

            owner = input(
                "Owner: "
            )

            acc = input(
                "Account Number: "
            )

            balance = float(
                input(
                    "Balance: "
                )
            )

            bank.add_account(
                SavingsAccount(
                    owner,
                    acc,
                    balance
                )
            )

        elif choice == "2":

            owner = input(
                "Owner: "
            )

            acc = input(
                "Account Number: "
            )

            balance = float(
                input(
                    "Balance: "
                )
            )

            bank.add_account(
                CheckingAccount(
                    owner,
                    acc,
                    balance
                )
            )

        elif choice == "3":

            owner = input(
                "Owner: "
            )

            acc = input(
                "Account Number: "
            )

            loan = float(
                input(
                    "Loan Amount: "
                )
            )

            bank.add_account(
                LoanAccount(
                    owner,
                    acc,
                    loan
                )
            )

        elif choice == "4":

            acc = input(
                "Account: "
            )

            amount = float(
                input(
                    "Amount: "
                )
            )

            account = bank.find_account(
                acc
            )

            if account:
                account.deposit(amount)

        elif choice == "5":

            acc = input(
                "Account: "
            )

            amount = float(
                input(
                    "Amount: "
                )
            )

            account = bank.find_account(
                acc
            )

            if account:
                account.withdraw(amount)

        elif choice == "6":

            sender = input(
                "From: "
            )

            receiver = input(
                "To: "
            )

            amount = float(
                input(
                    "Amount: "
                )
            )

            bank.transfer(
                sender,
                receiver,
                amount
            )

        elif choice == "7":
            bank.show_accounts()

        elif choice == "8":

            for account in bank.accounts:

                if isinstance(
                    account,
                    SavingsAccount
                ):
                    account.apply_interest()

            print(
                "Interest applied."
            )

        elif choice == "9":

            print(
                "Bank:",
                BankAccount.bank_name
            )

            print(
                "Accounts:",
                BankAccount.total_accounts
            )

            print(
                "Total Balance:",
                bank.total_balance()
            )

        elif choice == "10":

            acc = input(
                "Account: "
            )

            account = bank.find_account(
                acc
            )

            if account:
                account.show_history()

        elif choice == "11":

            rate = float(
                input(
                    "New Rate: "
                )
            )

            BankAccount.change_interest_rate(
                rate
            )

        elif choice == "0":
            break

        else:
            print(
                "Invalid option"
            )

    except ValueError as e:
        print(
            "Input Error:",
            e
        )

    except Exception as e:
        print(
            "Unexpected Error:",
            e
        )
