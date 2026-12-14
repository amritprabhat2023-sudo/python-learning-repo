"""
Basic file I/O: open(), read/write/append modes, and why `with` is the
right way to handle files.
"""

import os

# This demo file writes into the SAME folder as this script, and cleans up
# after itself, so running it repeatedly is always safe.
demo_file = os.path.join(os.path.dirname(__file__), "_demo_output.txt")

# --- Writing to a file: mode "w" creates the file (or OVERWRITES it if it exists) ---
with open(demo_file, "w") as f:
    f.write("Line 1\n")
    f.write("Line 2\n")
# GOTCHA: "w" mode ERASES any existing content in the file immediately when opened.

# --- The `with` statement automatically closes the file for you, even if
# an error happens inside the block. Without `with`, you'd have to
# remember to call f.close() manually (easy to forget, causes resource leaks).

# --- Reading the whole file at once ---
with open(demo_file, "r") as f:
    content = f.read()
print(repr(content))

# --- Reading line by line (memory-efficient for big files) ---
with open(demo_file, "r") as f:
    for line in f:
        print("Line:", line.strip())  # .strip() removes the trailing '\n'

# --- Reading all lines into a list ---
with open(demo_file, "r") as f:
    lines = f.readlines()
print(lines)  # ['Line 1\n', 'Line 2\n']

# --- Appending: mode "a" adds to the END of the file without erasing it ---
with open(demo_file, "a") as f:
    f.write("Line 3 (appended)\n")

with open(demo_file, "r") as f:
    print(f.read())

# --- Checking whether a file exists before reading it ---
if os.path.exists(demo_file):
    print(f"{demo_file} exists")

# Cleanup so this file can be re-run cleanly.
os.remove(demo_file)
print("Demo file cleaned up.")


if __name__ == "__main__":
    print("--- Running 22_basic_file_io.py ---")
    notes_path = os.path.join(os.path.dirname(__file__), "_notes.txt")
    with open(notes_path, "w") as f:
        f.write("Remember to practice Python daily.\n")
    with open(notes_path, "r") as f:
        print("Notes content:", f.read().strip())
    os.remove(notes_path)  # cleanup
