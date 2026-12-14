"""
Tuples: an ordered, IMMUTABLE collection. Covers creation, unpacking, and
when to prefer a tuple over a list.
"""

point = (3, 4)
single_item = (5,)   # GOTCHA: a trailing comma is REQUIRED for a 1-item tuple.
not_a_tuple = (5)    # this is just an int in parentheses, NOT a tuple!
print(type(single_item), type(not_a_tuple))

# Parentheses are optional in many contexts -- Python sees the commas.
coordinates = 10, 20
print(coordinates, type(coordinates))

# --- Indexing and slicing work the same as lists ---
print(point[0], point[-1])
print(point[0:1])

# --- Immutability: you cannot change, add, or remove elements ---
try:
    point[0] = 99
except TypeError as e:
    print("Tuples can't be modified:", e)

# --- Unpacking: assign each element to a variable in one line ---
x, y = point
print(f"x={x}, y={y}")

# Extended unpacking with *  -- grabs "the rest" into a list.
first, *middle, last = (1, 2, 3, 4, 5)
print(first, middle, last)  # 1 [2, 3, 4] 5

# Common real-world use: a function returning multiple values actually
# returns a tuple, and you unpack it on the call site.
def min_max(numbers):
    return min(numbers), max(numbers)  # this creates a tuple (min, max)

lowest, highest = min_max([4, 1, 9, 2])
print(lowest, highest)

# --- Why use a tuple instead of a list? ---
# 1. Immutability communicates "this data should never change" (e.g. a
#    fixed coordinate, RGB color, or a database row).
# 2. Tuples can be used as dictionary keys or set elements; lists cannot,
#    because keys/set-elements must be hashable, and lists are mutable
#    (so not hashable).
locations = {(28.6, 77.2): "Delhi", (19.0, 72.8): "Mumbai"}
print(locations[(28.6, 77.2)])


if __name__ == "__main__":
    print("--- Running 09_tuples.py ---")
    rgb = (255, 99, 71)  # "tomato" color, immutable by nature -- it IS the color
    r, g, b = rgb
    print(f"RGB -> red={r}, green={g}, blue={b}")
