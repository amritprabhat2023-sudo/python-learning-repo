"""
Loops: for loops, while loops, and range(). Covers looping over different
kinds of collections.
"""

# --- range(stop) / range(start, stop) / range(start, stop, step) ---
for i in range(5):          # 0, 1, 2, 3, 4 -- stop is EXCLUDED
    print(i, end=" ")
print()

for i in range(2, 10, 2):   # 2, 4, 6, 8
    print(i, end=" ")
print()

for i in range(10, 0, -1):  # counting down: 10, 9, ..., 1
    print(i, end=" ")
print()

# --- Looping over a list ---
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# --- enumerate() gives you the index AND the value together ---
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

for index, fruit in enumerate(fruits, start=1):  # start counting from 1
    print(f"{index}: {fruit}")

# --- Looping over a dict (see 11_dictionaries.py for more detail) ---
prices = {"apple": 50, "banana": 30}
for name, price in prices.items():
    print(f"{name} costs {price}")

# --- zip() loops over two lists together, pairing them up by position ---
names = ["Aditi", "Rohan"]
scores = [85, 92]
for name, score in zip(names, scores):
    print(f"{name}: {score}")

# --- while loop: repeats as long as a condition is True ---
count = 0
while count < 5:
    print(f"count = {count}")
    count += 1  # GOTCHA: forgetting this line causes an INFINITE loop

# while True + break is a common pattern for "loop until some condition inside"
attempts = 0
while True:
    attempts += 1
    if attempts >= 3:
        print("Reached max attempts, stopping.")
        break


if __name__ == "__main__":
    print("--- Running 13_loops.py ---")
    total = 0
    for n in range(1, 6):
        total += n
    print(f"Sum of 1 to 5 using a for loop: {total}")
