"""
Conditionals: if / elif / else, truthy vs falsy values, and the ternary
(conditional) expression.
"""

age = 20

if age < 13:
    print("Child")
elif age < 20:
    print("Teenager")
else:
    print("Adult")

# --- Truthy / falsy: Python evaluates any value's "truthiness" in an if ---
# Falsy values: 0, 0.0, "", [], {}, (), set(), None, False
# Everything else is truthy.
values = [0, 1, "", "text", [], [1], {}, None, False, True]
for v in values:
    print(f"{v!r} is {'truthy' if v else 'falsy'}")

# This is why you'll often see idiomatic checks like:
name = ""
if not name:                 # instead of: if name == ""
    print("Name is empty")

items = []
if not items:                # instead of: if len(items) == 0
    print("List is empty")

# --- Ternary (conditional) expression: an inline if/else that returns a value ---
score = 75
result = "Pass" if score >= 40 else "Fail"
print(result)

# Ternaries can be chained, but readability suffers fast -- use with care.
grade = "A" if score >= 90 else "B" if score >= 75 else "C" if score >= 60 else "F"
print(grade)

# --- Combining conditions ---
temperature = 30
is_raining = False
if temperature > 25 and not is_raining:
    print("Good day for a walk")

# GOTCHA: comparing with 'is' vs '==' -- use 'is' only for None/True/False
# or identity checks, use '==' for value equality.
x = None
if x is None:      # correct, idiomatic way to check for None
    print("x is None")


if __name__ == "__main__":
    print("--- Running 12_conditionals.py ---")
    marks = 82
    if marks >= 90:
        grade_label = "A+"
    elif marks >= 75:
        grade_label = "A"
    elif marks >= 60:
        grade_label = "B"
    else:
        grade_label = "C"
    print(f"Marks: {marks} -> Grade: {grade_label}")
