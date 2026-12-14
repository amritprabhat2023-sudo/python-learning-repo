"""
Exception handling basics: try / except / else / finally, and catching
specific exception types.
"""

# --- Basic try/except ---
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Can't divide by zero!")

# --- Catching the exception object to inspect its message ---
try:
    number = int("not a number")
except ValueError as e:
    print(f"Conversion failed: {e}")

# --- Catching MULTIPLE specific exception types ---
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: division by zero")
        return None
    except TypeError:
        print("Error: both arguments must be numbers")
        return None

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide(10, "a"))

# GOTCHA: catching bare `except:` (or `except Exception:`) hides ALL
# errors, including bugs you didn't anticipate, making debugging painful.
# Always catch the SPECIFIC exception type you expect.
try:
    risky_value = [1, 2, 3][10]
except IndexError as e:          # specific -- good
    print(f"Index error: {e}")
# except:                          # BAD -- catches everything silently, avoid this

# --- else: runs only if the try block did NOT raise an exception ---
try:
    value = int("42")
except ValueError:
    print("conversion failed")
else:
    print(f"Conversion succeeded, value is {value}")  # only runs if no exception

# --- finally: ALWAYS runs, whether an exception happened or not ---
# Commonly used for cleanup (closing files/connections) that must happen
# no matter what.
def read_something():
    try:
        print("Trying to read...")
        raise ValueError("simulated failure")
    except ValueError as e:
        print(f"Handled: {e}")
    finally:
        print("Cleanup: this always runs")

read_something()

# --- Raising your own exceptions ---
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age

try:
    set_age(-5)
except ValueError as e:
    print(f"Caught: {e}")


if __name__ == "__main__":
    print("--- Running 21_exceptions_basics.py ---")

    def get_item(lst, index):
        try:
            return lst[index]
        except IndexError:
            return "Index out of range!"

    print(get_item([1, 2, 3], 1))
    print(get_item([1, 2, 3], 10))
