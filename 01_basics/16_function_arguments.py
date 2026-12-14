"""
Function arguments in depth: positional vs keyword, *args, **kwargs, and
keyword-only arguments.
"""

# --- Positional vs keyword arguments ---
def describe_pet(name, animal_type):
    print(f"{name} is a {animal_type}")

describe_pet("Rex", "dog")                       # positional -- order matters
describe_pet(animal_type="cat", name="Whiskers")  # keyword -- order doesn't matter
describe_pet("Rex", animal_type="dog")            # mixing is fine, positional must come first

# --- *args: collects any extra POSITIONAL arguments into a tuple ---
def add_all(*numbers):
    print(type(numbers))  # <class 'tuple'>
    return sum(numbers)

print(add_all(1, 2, 3))
print(add_all(1, 2, 3, 4, 5))
print(add_all())  # works with zero args too -> 0

# --- **kwargs: collects any extra KEYWORD arguments into a dict ---
def print_profile(**details):
    print(type(details))  # <class 'dict'>
    for key, value in details.items():
        print(f"{key}: {value}")

print_profile(name="Dev", age=30, city="Pune")

# --- Combining regular params, *args, and **kwargs (this exact order is required) ---
def build_order(customer, *items, **options):
    print(f"Customer: {customer}")
    print(f"Items: {items}")
    print(f"Options: {options}")

build_order("Neha", "pen", "notebook", gift_wrap=True, priority="express")

# --- Unpacking when CALLING a function (the reverse direction) ---
def add3(a, b, c):
    return a + b + c

values = [1, 2, 3]
print(add3(*values))  # unpacks list into 3 positional args -> add3(1, 2, 3)

kwargs_dict = {"a": 10, "b": 20, "c": 30}
print(add3(**kwargs_dict))  # unpacks dict into keyword args -> add3(a=10, b=20, c=30)

# --- Keyword-only arguments: anything after a bare * must be passed by keyword ---
def create_user(username, *, is_admin=False):
    print(f"{username}, admin={is_admin}")

create_user("neha", is_admin=True)   # OK
try:
    create_user("neha", True)  # this fails -- is_admin can't be positional
except TypeError as e:
    print("Error:", e)


if __name__ == "__main__":
    print("--- Running 16_function_arguments.py ---")

    def make_invoice(customer, *item_names, **charges):
        print(f"Invoice for {customer}")
        print(f"Items: {', '.join(item_names)}")
        total = sum(charges.values())
        print(f"Total charges: {total}")

    make_invoice("Rohit", "Laptop", "Mouse", shipping=100, tax=250)
