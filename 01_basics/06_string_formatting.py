"""
String formatting: f-strings (modern, preferred), .format(), and % formatting (legacy).
"""

name = "Meera"
age = 28
pi = 3.14159265

# --- f-strings (Python 3.6+, use this by default) ---
print(f"My name is {name} and I am {age} years old.")
print(f"Pi rounded to 2 decimals: {pi:.2f}")   # format spec after ':'
print(f"{age * 2 = }")                          # '=' shows the expression AND its value (debugging aid)
print(f"{name.upper()}")                        # expressions/method calls work inside {}

# Alignment and padding inside f-strings.
print(f"[{name:10}]")   # left-align in a 10-char field (default for strings)
print(f"[{age:5}]")     # right-align in a 5-char field (default for numbers)
print(f"[{age:<5}][{age:>5}][{age:^5}]")  # explicit left/right/center align
print(f"{1000000:,}")   # 1,000,000 -- thousands separator
print(f"{0.4567:.1%}")  # 45.7% -- percentage formatting

# --- .format() method (older style, still seen in existing codebases) ---
print("My name is {} and I am {} years old.".format(name, age))
print("{0} is {1}. {0} likes Python.".format(name, age))  # reuse by index
print("{n} is {a} years old.".format(n=name, a=age))       # by keyword

# --- % formatting (legacy C-style, rarely used in new code but you'll see it) ---
print("My name is %s and I am %d years old." % (name, age))
print("Pi is %.2f" % pi)

# GOTCHA: f-strings evaluate the expression at RUNTIME each time the line
# runs -- unlike .format(), you can't reuse an f-string as a template.
template = "{} scored {}"  # this CAN be reused with different values later
print(template.format("Team A", 95))
print(template.format("Team B", 88))


if __name__ == "__main__":
    print("--- Running 06_string_formatting.py ---")
    product = "Notebook"
    price = 49.5
    qty = 3
    print(f"{qty} x {product} @ ₹{price:.2f} each = ₹{qty * price:.2f}")
