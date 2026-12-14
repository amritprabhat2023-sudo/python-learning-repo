"""
Type conversion (casting): int(), str(), float(), bool() and the difference
between Python doing it automatically (implicit) versus you doing it yourself
(explicit).
"""

# --- Explicit conversion: you call the function yourself ---
num_str = "42"
num_int = int(num_str)          # str -> int
print(num_int, type(num_int))

price_str = "19.99"
price_float = float(price_str)  # str -> float
print(price_float, type(price_float))

count = 7
count_str = str(count)          # int -> str
print(count_str, type(count_str))

# float -> int TRUNCATES (cuts off) the decimal part, it does not round.
print(int(9.9))   # 9, not 10
print(int(-9.9))  # -9, not -10

# GOTCHA: int() on a string only works if the string looks like a whole
# number. int("42.0") raises ValueError -- you'd need float() first.
try:
    int("42.0")
except ValueError as e:
    print("int('42.0') failed:", e)
print(int(float("42.0")))  # this works: str -> float -> int

# bool() conversion: almost everything is True except these "falsy" values:
# 0, 0.0, "", [], {}, (), set(), None, False itself.
print(bool(0), bool(1), bool(""), bool("a"), bool([]), bool([1]), bool(None))

# --- Implicit conversion: Python does it automatically in certain cases ---
# This only happens between numeric types (int/float/bool), NEVER str<->int
# automatically -- that always needs an explicit call.
result = 5 + 2.0     # int + float -> Python converts 5 to 5.0 automatically
print(result, type(result))  # 7.0 <class 'float'>

result2 = True + 5   # bool + int -> True becomes 1 automatically
print(result2)       # 6

# This is the single most common beginner error: mixing str and int directly.
try:
    print("Age: " + 25)
except TypeError as e:
    print("Error:", e)
print("Age: " + str(25))  # fixed with explicit conversion


if __name__ == "__main__":
    print("--- Running 03_type_conversion.py ---")
    user_input = "100"  # input() always returns a string, even for numbers
    total = int(user_input) + 50
    print(f"'{user_input}' converted to int and added to 50 gives: {total}")
