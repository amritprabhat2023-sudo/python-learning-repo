"""
Modules and imports: import, from...import, aliasing, and how your own
files can become importable modules.
"""

# --- Importing a whole standard library module ---
import math
print(math.sqrt(16))   # access with module_name.function_name
print(math.pi)

# --- Importing specific names from a module ---
from math import sqrt, pi
print(sqrt(25))   # no need for the "math." prefix now
print(pi)

# --- Aliasing with `as` (very common for long or conventionally-shortened names) ---
import math as m
print(m.floor(4.7))

# You'll see this convention constantly in real code, e.g.:
#   import numpy as np
#   import pandas as pd

# --- Importing everything with * (generally AVOID this) ---
# from math import *
# GOTCHA: this pollutes your namespace with every name from that module,
# which can silently overwrite your own variables/functions and makes it
# unclear where a name came from when reading the code later.

# --- How Python finds modules ---
import sys
# sys.path is the list of directories Python searches for modules/packages.
print(len(sys.path) > 0)  # just confirming it's a non-empty list

# --- Creating your own importable module ---
# Any .py file is automatically a module. If you had a file `helpers.py`
# in the same folder with:
#
#   def double(x):
#       return x * 2
#
# You could then do, from another file in the same folder:
#   import helpers
#   helpers.double(5)
#
# or:
#   from helpers import double
#   double(5)

# --- __name__ trick, explained fully here ---
# Every module has a built-in __name__ variable.
# - If the file is run directly (`python file.py`), __name__ == "__main__"
# - If the file is imported by another file, __name__ == "the_filename" (without .py)
# This is why every file in this repo wraps its demo code in:
#     if __name__ == "__main__":
# so importing a file for its functions doesn't also run its demo prints.
print(f"This file's __name__ right now is: {__name__}")


if __name__ == "__main__":
    print("--- Running 20_modules_and_imports.py ---")
    import random
    print(f"Random number between 1-10: {random.randint(1, 10)}")
    import datetime
    print(f"Today's date: {datetime.date.today()}")
