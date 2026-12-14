"""
Lists: an ordered, mutable collection. Covers creation, indexing, slicing,
mutation, and the most commonly used methods.
"""

fruits = ["apple", "banana", "cherry"]

# --- Indexing and slicing work just like strings ---
print(fruits[0])     # 'apple'
print(fruits[-1])    # 'cherry'
print(fruits[0:2])   # ['apple', 'banana']

# --- Lists ARE mutable -- unlike strings, you can change them in place ---
fruits[1] = "blueberry"
print(fruits)

# --- Adding items ---
fruits.append("date")           # adds to the end
fruits.insert(1, "apricot")     # inserts at a specific index
fruits.extend(["fig", "grape"]) # adds multiple items from another iterable
print(fruits)

# --- Removing items ---
fruits.remove("date")   # removes the FIRST matching value (raises ValueError if not found)
popped = fruits.pop()   # removes and returns the LAST item (or pop(i) for a specific index)
print(popped, fruits)
del fruits[0]           # removes by index, no return value
print(fruits)

# --- Other common operations ---
numbers = [5, 3, 8, 1, 9, 3]
print(len(numbers))          # length
print(sorted(numbers))       # returns a NEW sorted list, original unchanged
numbers.sort()                # sorts numbers IN PLACE (mutates it), returns None
print(numbers)
numbers.reverse()             # reverses in place
print(numbers)
print(numbers.count(3))       # how many times 3 appears
print(3 in numbers)           # membership check -> True/False

# GOTCHA: assigning a list to a new name does NOT copy it -- both names
# point to the SAME list in memory. Mutating one affects the other.
original = [1, 2, 3]
alias = original
alias.append(4)
print(original)  # [1, 2, 3, 4] -- original changed too!

# To actually copy a list, use .copy(), list(), or a slice [:].
real_copy = original.copy()
real_copy.append(99)
print(original, real_copy)  # original is untouched this time

# List comprehension -- a concise way to build a list (more in 09_comprehensions.py)
squares = [n ** 2 for n in range(1, 6)]
print(squares)


if __name__ == "__main__":
    print("--- Running 08_lists.py ---")
    cart = ["notebook", "pen"]
    cart.append("eraser")
    print(f"Cart has {len(cart)} items: {cart}")
