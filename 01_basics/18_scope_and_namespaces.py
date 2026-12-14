"""
Scope and namespaces: local vs global variables, the `global` keyword,
and `nonlocal` for nested functions.
"""

# --- Local scope: variables defined inside a function only exist there ---
def my_function():
    local_var = "I only exist inside this function"
    print(local_var)

my_function()
try:
    print(local_var)  # NameError -- local_var doesn't exist out here
except NameError as e:
    print("Error:", e)

# --- Global scope: variables defined at the top level of the file ---
counter = 0  # global variable

def increment_wrong():
    counter += 1  # UnboundLocalError! Assigning to `counter` makes Python
                  # treat it as a NEW local variable inside this function,
                  # and you can't read it before assigning it either.

try:
    increment_wrong()
except UnboundLocalError as e:
    print("Error:", e)

def increment_correct():
    global counter          # tells Python: use the GLOBAL counter, don't make a local one
    counter += 1

increment_correct()
increment_correct()
print(counter)  # 2

# GOTCHA: you only need `global` when you REASSIGN a global variable.
# Just READING a global (or mutating a mutable object like a list) works fine.
items = []
def add_item(item):
    items.append(item)  # this MUTATES the existing list -- no `global` needed
    # items = [item]     # this WOULD need `global` -- it reassigns the name

add_item("apple")
print(items)

# --- nonlocal: for a nested (inner) function that wants to modify a
# variable from its ENCLOSING function (not global, one level up) ---
def outer():
    count = 0

    def inner():
        nonlocal count  # refers to `count` in outer(), not a new local one
        count += 1
        return count

    print(inner())
    print(inner())
    print(inner())

outer()

# Scope lookup order in Python: Local -> Enclosing -> Global -> Built-in (LEGB)


if __name__ == "__main__":
    print("--- Running 18_scope_and_namespaces.py ---")

    def make_counter():
        count = 0
        def counter():
            nonlocal count
            count += 1
            return count
        return counter

    my_counter = make_counter()
    print(my_counter(), my_counter(), my_counter())  # 1 2 3 -- each call remembers state
