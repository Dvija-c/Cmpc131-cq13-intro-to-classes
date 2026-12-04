class SavingsAccount:

    def __init__(self, account_id, balance, previous_balance, annual_interest_rate):
        self.account_id = int(account_id)
        self.balance = float(balance)
        self.previous_balance = float(previous_balance)
        self.annual_interest_rate = float(annual_interest_rate)

    def set_interest_rate(self, new_annual_interest_rate):
        self.annual_interest_rate = float(new_annual_interest_rate)

    def get_monthly_interest_rate(self):
        return (self.annual_interest_rate / 12) / 100

    def get_monthly_interest(self):
        return self.balance * self.get_monthly_interest_rate()

    def get_balance_change_percent(self):
        return ((self.balance - self.previous_balance) / self.previous_balance) * 100

    def withdraw(self, amount):
        amount = float(amount)
        if amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount

    def deposit(self, amount):
        amount = float(amount)
        self.balance += amount


def main():
    account = SavingsAccount(1122, 20000.0, 18500.0, 4.5)

    account.withdraw(2500.0)

    account.deposit(3000.0)

    monthly_rate = account.get_monthly_interest_rate()
    monthly_interest = account.get_monthly_interest()
    balance_change_pct = account.get_balance_change_percent()

    print(f"Account ID: {account.account_id}")
    print(f"Current Balance: ${account.balance:,.2f}")
    print(f"Monthly Interest Rate: {monthly_rate:.6f} ({monthly_rate * 100:.4f}%)")
    print(f"Monthly Interest: ${monthly_interest:,.2f}")
    print(f"Balance Change from Previous Period: {balance_change_pct:.2f}%")


if __name__ == "__main__":
    main()