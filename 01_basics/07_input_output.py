"""
Basic input/output: input(), and print() options like sep and end.
"""

# print() joins arguments with a space (sep=" ") and ends with a newline
# (end="\n") by default. Both can be customized.
print("a", "b", "c")                    # a b c
print("a", "b", "c", sep="-")           # a-b-c
print("a", "b", "c", sep="-", end="!\n")  # a-b-c!

# Printing without a trailing newline lets you build a line across multiple
# print() calls.
print("Loading", end="")
for _ in range(3):
    print(".", end="")
print(" done")  # "Loading... done"

# input() ALWAYS returns a string, no matter what the user types. You must
# convert it explicitly if you need a number (see 03_type_conversion.py).
#
# NOTE: input() pauses the program waiting for keyboard input, which isn't
# useful in an automated/non-interactive run, so the demo below is skipped
# unless you uncomment it and run this file directly in a real terminal.

# name = input("What is your name? ")
# print(f"Hello, {name}!")

# age_str = input("How old are you? ")
# age = int(age_str)  # convert to int before doing math
# print(f"Next year you'll be {age + 1}.")


def simulate_input_workflow(raw_name: str, raw_age: str) -> None:
    """
    Shows the exact pattern you'd use with real input(), but with fixed
    values so this file can run non-interactively for the demo below.
    """
    name = raw_name.strip().title()
    age = int(raw_age)  # would raise ValueError if user typed non-numeric text
    print(f"Hello, {name}! Next year you'll be {age + 1}.")


if __name__ == "__main__":
    print("--- Running 07_input_output.py ---")
    print("(input() calls above are commented out so this runs without waiting for you)")
    simulate_input_workflow("  priya  ", "24")
