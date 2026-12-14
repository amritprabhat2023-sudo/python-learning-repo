"""
Operators: arithmetic, comparison, logical, bitwise, and assignment.
Teaches: what each operator does and a few beginner gotchas (// vs /, chained comparisons).
"""

# --- Arithmetic operators ---
a, b = 10, 3
print(a + b)   # 13  addition
print(a - b)   # 7   subtraction
print(a * b)   # 30  multiplication
print(a / b)   # 3.3333... true division -- ALWAYS returns a float
print(a // b)  # 3   floor division -- rounds DOWN to nearest whole number
print(a % b)   # 1   modulo -- remainder after division
print(a ** b)  # 1000 exponent -- a to the power of b

# GOTCHA: floor division rounds toward negative infinity, not toward zero.
print(-7 // 2)  # -4, not -3

# --- Comparison operators (return a bool) ---
print(a == b)  # equal to
print(a != b)  # not equal to
print(a > b, a < b, a >= b, a <= b)

# Python allows chained comparisons -- this is NOT common in other languages.
x = 5
print(1 < x < 10)  # True -- equivalent to (1 < x) and (x < 10)

# --- Logical operators ---
is_adult = True
has_id = False
print(is_adult and has_id)  # False -- both must be True
print(is_adult or has_id)   # True -- at least one must be True
print(not is_adult)         # False -- flips the bool

# GOTCHA: `and`/`or` return one of the actual operands, not always True/False.
print("" or "default value")   # "default value" -- because "" is falsy
print("hello" and "world")     # "world" -- because "hello" is truthy, so it evaluates the second

# --- Bitwise operators (operate on the binary representation of integers) ---
print(5 & 3)   # 1  AND on bits
print(5 | 3)   # 7  OR on bits
print(5 ^ 3)   # 6  XOR on bits
print(~5)      # -6 NOT (inverts all bits)
print(5 << 1)  # 10 left shift (multiply by 2)
print(5 >> 1)  # 2  right shift (divide by 2, floor)

# --- Assignment operators (shorthand for updating a variable) ---
counter = 10
counter += 5   # same as counter = counter + 5
print(counter)
counter -= 3
counter *= 2
counter //= 4
print(counter)


if __name__ == "__main__":
    print("--- Running 04_operators.py ---")
    price = 250
    quantity = 3
    discount_percent = 10

    subtotal = price * quantity
    discount_amount = subtotal * discount_percent // 100  # floor division to keep it a whole number
    final_price = subtotal - discount_amount

    print(f"Subtotal: {subtotal}, Discount: {discount_amount}, Final: {final_price}")
