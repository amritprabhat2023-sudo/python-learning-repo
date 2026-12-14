"""
Lambda functions: small, anonymous, one-expression functions, and their
common pairing with map(), filter(), and sorted().
"""

# A lambda is just a shorthand for a tiny function with no name.
square = lambda x: x ** 2
print(square(5))  # 25

# Equivalent regular function, for comparison:
def square_regular(x):
    return x ** 2
print(square_regular(5))

# Lambdas can take multiple arguments, but the body must be a SINGLE
# expression (no statements, no multiple lines, no assignments).
add = lambda a, b: a + b
print(add(3, 4))

# --- map(): applies a function to every item in an iterable ---
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))  # map() returns a lazy iterator, so wrap in list()
print(squared)

# --- filter(): keeps only items where the function returns True ---
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)

# --- sorted(): lambdas are commonly used as the `key` for custom sorting ---
people = [("Amit", 25), ("Sara", 19), ("Dev", 32)]
by_age = sorted(people, key=lambda person: person[1])
print(by_age)

words = ["banana", "kiwi", "apple", "fig"]
by_length = sorted(words, key=lambda w: len(w))
print(by_length)

# GOTCHA: overusing lambdas hurts readability. If the logic is more than
# one simple expression, or you need to reuse it, write a normal named
# function instead -- that's not "worse Python", it's the RIGHT choice.
def sort_key(person):
    return person[1]
by_age_readable = sorted(people, key=sort_key)
print(by_age_readable)

# List comprehensions are often clearer than map()/filter() with a lambda:
print([x ** 2 for x in numbers])            # instead of map()
print([x for x in numbers if x % 2 == 0])   # instead of filter()


if __name__ == "__main__":
    print("--- Running 17_lambda_functions.py ---")
    products = [{"name": "Pen", "price": 10}, {"name": "Bag", "price": 500}, {"name": "Book", "price": 150}]
    cheapest_first = sorted(products, key=lambda p: p["price"])
    for p in cheapest_first:
        print(f"{p['name']}: ₹{p['price']}")
