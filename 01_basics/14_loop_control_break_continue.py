"""
Loop control: break, continue, the lesser-known for/while...else clause,
and nested loops.
"""

# --- break: exits the loop immediately, skipping any remaining iterations ---
for n in range(10):
    if n == 5:
        break
    print(n, end=" ")
print("<- stopped at 5 with break")

# --- continue: skips the REST of the current iteration, loop keeps going ---
for n in range(10):
    if n % 2 == 0:
        continue  # skip even numbers
    print(n, end=" ")
print("<- only odd numbers printed with continue")

# --- for/while...else: the else block runs ONLY IF the loop completes
# WITHOUT hitting a break. This is a lesser-known but genuinely useful
# Python feature, often used for "search" loops.
def has_duplicate(items):
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                print(f"Duplicate found: {items[i]}")
                break
        else:
            continue  # only reached if inner loop did NOT break
        break  # this runs if inner loop DID break, stopping the outer loop too
    else:
        print("No duplicates found")

has_duplicate([1, 2, 3, 4])
has_duplicate([1, 2, 3, 2])

# Simpler, more common else example:
target = 7
numbers = [2, 4, 6, 8]
for n in numbers:
    if n == target:
        print("Found it!")
        break
else:
    print(f"{target} not found in the list")  # runs because break never happened

# --- Nested loops: a loop inside another loop ---
for row in range(3):
    for col in range(3):
        print(f"({row},{col})", end=" ")
    print()  # newline after each row

# break only exits the INNERMOST loop, not all of them -- a common gotcha.
for row in range(3):
    for col in range(3):
        if col == 1:
            break  # only breaks the inner (col) loop
        print(f"row={row}, col={col}")


if __name__ == "__main__":
    print("--- Running 14_loop_control_break_continue.py ---")
    numbers = [4, 8, 15, 16, 23, 42]
    for n in numbers:
        if n > 20:
            print(f"First number over 20: {n}")
            break
    else:
        print("No number over 20 found")
