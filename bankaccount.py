class BankAccount:
    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active
        self._history = []
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if  self.is_active==False:
            raise ValueError("Account is blocked")
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"Account {self.owner} | Balance: {self.balance} Toman"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance < other.balance

    def __add__(self, other):

        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = self.owner + " & " + other.owner
        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        if self.is_active==False:
            return False
        elif self.balance == 0:
            return False
        else:
            return True

def main():

    print("=== Bank Account Management System ===")
    account = BankAccount("Ali", 5000)

    print("\n--- Account Information ---")
    print(account)
    print("Owner:", account.owner)
    print("Balance:", account.balance)
    print("Repr:", repr(account))

    print("\n--- Deposit and Withdraw ---")

    account.deposit(2000)
    print("After Deposit:", account.balance)

    account.withdraw(1000)
    print("After Withdrawal:", account.balance)


    print("\n--- Transaction History ---")

    print("History:", account.history)
    print("Number of Transactions:", len(account))

    print("First Transaction:", account[0])
    print("Second Transaction:", account[1])


    print("\n--- Balance Validation ---")

    try:
        account.balance = -500

    except ValueError as error:
        print("Error:", error)

    print("\n--- Second Account ---")

    acc2 = BankAccount("Reza", 3000)

    print(acc2)

    print("\n--- Comparison Operators ---")

    print("Account == acc2:", account == acc2)
    print("Account > acc2:", account > acc2)

    print("\n--- Adding Accounts ---")

    acc3 = account + acc2
    print("New Account:", acc3)
    print("New Owner:", acc3.owner)
    print("New Balance:", acc3.balance)

    print("\n--- In-place Addition---")
    account += 1000

    print("After += 1000:", account.balance)
    print("History:", account.history)

    print("\n--- Closing Account ---")

    account.close_account()

    print("Account Active:", account.is_active)

    try:
        account.deposit(500)

    except ValueError as error:
        print("Error:", error)


    print("\n--- Float Conversion ---")

    print("Float Balance:", float(account))

    print("\n--- Boolean Evaluation ---")

    if account:
        print("Account is active and has balance.")

    else:
        print("Account is inactive or has no balance.")


if __name__ == "__main__":
    main()    