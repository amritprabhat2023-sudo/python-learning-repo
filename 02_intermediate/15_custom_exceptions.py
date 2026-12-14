"""
Custom exceptions: defining your own exception classes (by subclassing
Exception) so callers can catch YOUR specific error types instead of
generic ones -- makes error handling precise and self-documenting.
"""


class InsufficientFundsError(Exception):
    """Raised when a withdrawal exceeds the available balance."""

    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        # Building a helpful message and passing it to the base Exception.
        super().__init__(
            f"Cannot withdraw {amount}: only {balance} available"
        )


class InvalidAmountError(ValueError):
    """
    Inheriting from ValueError (not just Exception) means callers who only
    know about ValueError can still catch this -- it "is a" ValueError too.
    """
    pass


class AccountError(Exception):
    """A base class for grouping related custom exceptions."""
    pass


class AccountFrozenError(AccountError):
    pass


class AccountNotFoundError(AccountError):
    pass


class Account:
    def __init__(self, balance):
        self.balance = balance
        self.frozen = False

    def withdraw(self, amount):
        if self.frozen:
            raise AccountFrozenError("This account is frozen")
        if amount <= 0:
            raise InvalidAmountError(f"Amount must be positive, got {amount}")
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount
        return self.balance


if __name__ == "__main__":
    acc = Account(100)

    try:
        acc.withdraw(500)
    except InsufficientFundsError as e:
        print(f"Caught custom exception: {e}")
        print(f"  Extra data available: balance={e.balance}, requested={e.amount}")

    try:
        acc.withdraw(-10)
    except ValueError as e:
        # Works even though we caught ValueError, not InvalidAmountError directly,
        # because InvalidAmountError IS-A ValueError.
        print(f"Caught as ValueError (inherited): {e}")

    acc.frozen = True
    try:
        acc.withdraw(10)
    except AccountError as e:
        # Catching the shared BASE class lets one except block handle
        # multiple related, specific exception types.
        print(f"Caught via base AccountError: {type(e).__name__}: {e}")

    print("\nWhy bother with custom exceptions instead of generic ones?")
    print("Because callers can catch EXACTLY what they expect and let")
    print("everything else propagate up as a real, visible bug.")
