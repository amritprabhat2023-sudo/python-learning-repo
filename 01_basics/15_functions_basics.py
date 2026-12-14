"""
Functions: def, parameters, return values, default arguments, and docstrings.
"""

def greet(name):
    """Return a greeting string for the given name."""
    return f"Hello, {name}!"

message = greet("Sara")
print(message)

# --- A function with no return statement returns None implicitly ---
def log_message(msg):
    print(f"[LOG] {msg}")
    # no return statement here

result = log_message("something happened")
print(result)  # None

# --- Default parameter values ---
def power(base, exponent=2):  # exponent defaults to 2 if not provided
    return base ** exponent

print(power(5))      # 25 (uses default exponent)
print(power(5, 3))   # 125 (overrides default)

# GOTCHA: default arguments are evaluated ONCE, when the function is
# defined -- NEVER use a mutable default value like a list or dict.
def add_item_wrong(item, bucket=[]):  # BAD: this list is shared across ALL calls!
    bucket.append(item)
    return bucket

print(add_item_wrong("a"))  # ['a']
print(add_item_wrong("b"))  # ['a', 'b']  <- surprising! same list reused

def add_item_correct(item, bucket=None):  # GOOD: create a new list each call
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

print(add_item_correct("a"))  # ['a']
print(add_item_correct("b"))  # ['b']  <- correct, independent lists

# --- Multiple return values (actually returns a tuple, see 09_tuples.py) ---
def divide(a, b):
    quotient = a // b
    remainder = a % b
    return quotient, remainder

q, r = divide(17, 5)
print(f"17 / 5 = {q} remainder {r}")

# --- Docstrings: describe what a function does; accessible via help() ---
def area_of_circle(radius):
    """
    Calculate the area of a circle.

    Args:
        radius: the circle's radius (must be a positive number)

    Returns:
        The area as a float.
    """
    return 3.14159 * radius ** 2

print(area_of_circle(4))
print(area_of_circle.__doc__)  # prints the docstring text


if __name__ == "__main__":
    print("--- Running 15_functions_basics.py ---")

    def calculate_total(price, tax_rate=0.18):
        return price + (price * tax_rate)

    print(f"Total with default tax: {calculate_total(1000)}")
    print(f"Total with custom tax: {calculate_total(1000, 0.05)}")
