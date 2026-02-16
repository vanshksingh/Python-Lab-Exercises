class BankAccount:
    """Minimal bank account model for OOP lab."""
    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError('Deposit must be positive')
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0 or amount > self.balance:
            raise ValueError('Invalid withdrawal amount')
        self.balance -= amount
        return self.balance
