"""
A closure is an inner function that "remembers" variables from its
enclosing (outer) function's scope, even after the outer function has
finished running. This is the mechanism decorators are built on.
"""


def make_multiplier(factor):
    def multiplier(number):
        # `factor` is not a local variable of multiplier(), nor global --
        # it's captured from the ENCLOSING scope of make_multiplier().
        return number * factor
    return multiplier


def make_counter():
    count = 0

    def increment():
        nonlocal count  # without this, `count += 1` would raise UnboundLocalError
        count += 1
        return count

    return increment


def make_bank_account(initial_balance):
    balance = initial_balance

    def deposit(amount):
        nonlocal balance
        balance += amount
        return balance

    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            raise ValueError("Insufficient funds")
        balance -= amount
        return balance

    # Returning multiple closures that all share the SAME captured `balance`.
    return deposit, withdraw


if __name__ == "__main__":
    double = make_multiplier(2)
    triple = make_multiplier(3)
    print(f"double(5) = {double(5)}")   # 10
    print(f"triple(5) = {triple(5)}")   # 15 -- each closure keeps its OWN `factor`

    counter1 = make_counter()
    counter2 = make_counter()
    print(counter1(), counter1(), counter1())  # 1 2 3 -- independent state
    print(counter2())                          # 1 -- separate closure, own count

    deposit, withdraw = make_bank_account(100)
    print(f"After deposit(50): {deposit(50)}")
    print(f"After withdraw(30): {withdraw(30)}")

    print("\nPitfall: closures inside a loop capture the VARIABLE, not its")
    print("value at creation time. All closures below share the same `i`:")
    funcs = []
    for i in range(3):
        funcs.append(lambda: i)
    print("Expected 0,1,2 but got:", [f() for f in funcs])  # -> 2, 2, 2

    print("Fix: force early binding with a default argument:")
    fixed_funcs = []
    for i in range(3):
        fixed_funcs.append(lambda i=i: i)  # i=i captures the CURRENT value now
    print("Correctly got:", [f() for f in fixed_funcs])  # -> 0, 1, 2
