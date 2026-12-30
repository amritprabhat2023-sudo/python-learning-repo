"""
Your very first Python program.
Teaches: the print() function, comments, and how a .py file gets run top-to-bottom.
"""

# This is a comment. Python ignores everything after the '#' on a line.
# Comments are for humans reading the code, not for the computer.

# print() sends text to the screen (the "console" or "terminal").
print("Hello, World!")

# You can print multiple things separated by commas -- print() joins them with a space.
print("Hello", "Python", "learner!")

# Strings can use single or double quotes -- both work the same way.
print('Single quotes work too.')

# A file with no comments or prints between statements just runs each line
# in order, from top to bottom. There is no "main" requirement in Python
# scripts -- but by convention, larger programs put their entry point inside
# an `if __name__ == "__main__":` block (used below and in every other file
# in this repo) so the file can also be imported elsewhere without running
# this code automatically.

# GOTCHA: print() always adds a newline at the end by default.
print("This line ends with a newline character.")
print("So this prints on the next line.")


def greet(name):
    """A tiny function -- more on functions in 15_functions_basics.py."""
    return f"Hello, {name}! Welcome to Python."


if __name__ == "__main__":
    # When you run `python 01_hello_world.py`, Python sets the special
    # variable __name__ to "__main__" for THIS file, so this block runs.
    # If this file were imported by another file instead, __name__ would be
    # "01_hello_world" and this block would NOT run automatically.
    print("--- Running 01_hello_world.py ---")
    message = greet("Learner")
    print(message)
    print("You just ran your first Python script successfully.")
    print("Congratulations! Ankit for installing GIT🎉")
