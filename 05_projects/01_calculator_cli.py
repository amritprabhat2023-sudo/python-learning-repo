"""
CLI Calculator
--------------
A simple interactive command-line calculator supporting +, -, *, /, ** (power).
No external dependencies. Demonstrates input validation and a clean run-loop.
"""

OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
    "**": lambda a, b: a ** b,
}


def get_number(prompt: str) -> float:
    """Keep asking until the user gives a valid number — never crash on bad input."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print(f"'{raw}' is not a valid number. Try again.")


def get_operator() -> str:
    while True:
        op = input(f"Choose an operator {list(OPERATIONS.keys())}: ").strip()
        if op in OPERATIONS:
            return op
        print(f"'{op}' is not supported. Pick one of {list(OPERATIONS.keys())}.")


def calculate(a: float, op: str, b: float) -> float:
    if op == "/" and b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return OPERATIONS[op](a, b)


def run_calculator():
    print("=== CLI Calculator ===  (type 'quit' at any prompt to exit)\n")
    while True:
        first_raw = input("\nFirst number (or 'quit'): ").strip()
        if first_raw.lower() == "quit":
            break
        try:
            a = float(first_raw)
        except ValueError:
            print("Not a valid number, try again.")
            continue

        op = get_operator()
        b = get_number("Second number: ")

        try:
            result = calculate(a, op, b)
            print(f"Result: {a} {op} {b} = {result}")
        except ZeroDivisionError as e:
            print(f"Error: {e}")

    print("\nGoodbye!")


def _self_test():
    """Non-interactive demo so this file shows real output when run directly in CI/without stdin."""
    examples = [(4, "+", 5), (10, "-", 3), (6, "*", 7), (9, "/", 3), (2, "**", 5)]
    print("=== Non-interactive demo of calculate() ===")
    for a, op, b in examples:
        print(f"{a} {op} {b} = {calculate(a, op, b)}")


if __name__ == "__main__":
    _self_test()
    print("\nNow try it interactively (Ctrl+C or type 'quit' to stop):")
    try:
        run_calculator()
    except (EOFError, KeyboardInterrupt):
        print("\nExited.")
