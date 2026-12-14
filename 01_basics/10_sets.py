"""
Sets: an unordered collection of UNIQUE items. Covers creation and the
mathematical set operations (union, intersection, difference).
"""

# Duplicates are automatically removed.
numbers = {1, 2, 2, 3, 3, 3, 4}
print(numbers)  # {1, 2, 3, 4}

# GOTCHA: {} creates an empty DICT, not an empty set. Use set() instead.
empty_dict = {}
empty_set = set()
print(type(empty_dict), type(empty_set))

# Sets are unordered -- don't rely on any particular order, and you cannot
# index into a set with numbers[0] (it will raise a TypeError).
try:
    numbers[0]
except TypeError as e:
    print("Sets aren't indexable:", e)

# --- Adding / removing ---
fruits = {"apple", "banana"}
fruits.add("cherry")
fruits.discard("banana")   # safe removal -- no error if item doesn't exist
fruits.remove("apple")     # removal -- RAISES KeyError if item doesn't exist
print(fruits)

# --- Set operations (great for comparing two collections) ---
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)   # union -- all unique elements from both: {1,2,3,4,5,6}
print(a & b)   # intersection -- elements in BOTH: {3,4}
print(a - b)   # difference -- in a but NOT in b: {1,2}
print(a ^ b)   # symmetric difference -- in exactly one, not both: {1,2,5,6}

print(a.issubset({1, 2, 3, 4, 5}))   # is every element of a in that set?
print(a.issuperset({1, 2}))          # does a contain every element of that set?

# --- Common real use: removing duplicates from a list quickly ---
raw_list = [1, 2, 2, 3, 1, 4]
unique_list = list(set(raw_list))
print(sorted(unique_list))  # sorted() because set() does not preserve order

# --- Membership testing is very fast with sets (much faster than a list
# for large collections), which is why sets are often used for "have I
# seen this before?" checks.
seen = set()
for item in ["a", "b", "a", "c", "b"]:
    if item not in seen:
        seen.add(item)
        print(f"First time seeing: {item}")


if __name__ == "__main__":
    print("--- Running 10_sets.py ---")
    students_math = {"Amit", "Priya", "Rahul"}
    students_science = {"Priya", "Sara", "Amit"}
    print(f"Students in both classes: {students_math & students_science}")
    print(f"Students in either class: {students_math | students_science}")
