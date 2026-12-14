"""
Encapsulation: Python's conventions for public / "protected" / "private"
attributes, name mangling, and why we use getter/setter METHODS (or
properties -- see 07_oop_properties.py) instead of exposing raw fields.
"""


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner            # public: anyone can read/write freely
        self._balance = balance       # "protected" by convention only (single _)
        self.__pin = "1234"           # "private": name-mangled (double __)

    def get_balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount

    def _check_pin(self, pin):
        # Leading underscore = "internal use, don't call this from outside"
        # -- it's a convention, Python does NOT enforce it technically.
        return pin == self.__pin


if __name__ == "__main__":
    acc = BankAccount("Amrit", 1000)

    # `_balance` is only "protected by convention" -- Python lets you touch it,
    # but doing so bypasses the validation in deposit()/withdraw(). Don't do this:
    print("Direct (discouraged) read:", acc._balance)

    acc.deposit(500)
    acc.withdraw(200)
    print("Balance via proper method:", acc.get_balance())

    try:
        acc.withdraw(10_000)
    except ValueError as e:
        print(f"Blocked as expected: {e}")

    # Name mangling demo: Python renames __pin to _BankAccount__pin internally,
    # specifically to avoid accidental clashes in subclasses.
    print("\nName mangling pitfall:")
    try:
        print(acc.__pin)  # AttributeError -- __pin isn't accessible by this name
    except AttributeError as e:
        print(f"As expected: {e}")
    print("But it's still reachable (not truly private!) via:", acc._BankAccount__pin)
