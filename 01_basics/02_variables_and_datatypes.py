"""
Variables and the core built-in data types: int, float, str, bool, and None.
Teaches: how Python variables work (dynamic typing) and how to inspect a value's type.
"""

# A variable is just a name pointing to a value. No need to declare a type
# up front -- Python figures out the type from the value itself.
age = 25                # int -- whole number
height_m = 1.75         # float -- decimal number
name = "Aditi"           # str -- text
is_student = True       # bool -- True or False
address = None          # NoneType -- represents "no value" / "nothing here"

# type() tells you what kind of value a variable currently holds.
print(type(age))        # <class 'int'>
print(type(height_m))   # <class 'float'>
print(type(name))       # <class 'str'>
print(type(is_student)) # <class 'bool'>
print(type(address))    # <class 'NoneType'>

# GOTCHA: Python is "dynamically typed" -- the SAME variable name can be
# reassigned to a completely different type. This is legal but can make
# code confusing if overused.
value = 10
print(value, type(value))
value = "now I'm a string"
print(value, type(value))

# Numbers: int has no size limit (limited only by memory), float is
# a 64-bit decimal approximation -- which means float math can be imprecise.
print(0.1 + 0.2)  # prints 0.30000000000000004, NOT exactly 0.3
# This happens because computers store floats in binary, and 0.1/0.2 can't
# be represented exactly in binary -- the same way 1/3 can't be written
# exactly in decimal. Never compare floats with == for this reason.

# bool is actually a subtype of int under the hood: True == 1, False == 0.
print(True + True)  # 2 -- this works because True behaves like 1

# Multiple assignment in one line.
x, y, z = 1, 2, 3
print(x, y, z)

# Same value to multiple variables.
a = b = c = 0
print(a, b, c)


if __name__ == "__main__":
    print("--- Running 02_variables_and_datatypes.py ---")
    balance = 1000.50
    owner = "Rahul"
    is_active = True
    nominee = None

    print(f"{owner}'s account balance is {balance}, active={is_active}, nominee={nominee}")
    print(f"Types -> balance: {type(balance).__name__}, owner: {type(owner).__name__}, "
          f"is_active: {type(is_active).__name__}, nominee: {type(nominee).__name__}")
