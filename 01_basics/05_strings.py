"""
Strings: creation, indexing, slicing, immutability, and the most-used methods.
"""

s = "Python Programming"

# --- Indexing: each character has a position, starting at 0 ---
print(s[0])    # 'P' -- first character
print(s[-1])   # 'g' -- negative index counts from the end

# --- Slicing: s[start:stop:step] -- stop is EXCLUDED ---
print(s[0:6])    # 'Python'
print(s[7:])     # 'Programming' -- leaving stop empty means "to the end"
print(s[:6])     # 'Python' -- leaving start empty means "from the beginning"
print(s[::-1])   # 'gnimmargorP nohtyP' -- step -1 reverses the string

# --- Immutability: strings CANNOT be changed in place ---
try:
    s[0] = "J"
except TypeError as e:
    print("Can't modify a string in place:", e)
# Instead, string operations always return a NEW string.
new_s = "J" + s[1:]
print(new_s)

# --- Common string methods (all return a new string, they don't mutate) ---
text = "  Hello, World!  "
print(text.strip())        # removes leading/trailing whitespace
print(text.lower())        # "  hello, world!  "
print(text.upper())        # "  HELLO, WORLD!  "
print(text.strip().replace("World", "Python"))  # chaining methods
print(s.split(" "))        # ['Python', 'Programming'] -- splits into a list
print("-".join(["a", "b", "c"]))  # 'a-b-c' -- opposite of split
print(s.startswith("Python"))  # True
print(s.endswith("ing"))       # True
print(s.find("Prog"))          # 7 -- index where substring starts, -1 if not found
print(s.count("o"))            # count occurrences of a substring
print(len(s))                  # length of the string

# GOTCHA: strings are compared character by character (like a dictionary
# order), and comparisons are case-sensitive.
print("apple" < "banana")  # True
print("Apple" == "apple")  # False -- 'A' (65) != 'a' (97) in ASCII

# Multi-line strings use triple quotes.
paragraph = """This spans
multiple lines."""
print(paragraph)


if __name__ == "__main__":
    print("--- Running 05_strings.py ---")
    full_name = "  amrit prabhat  "
    cleaned = full_name.strip().title()  # .title() capitalizes each word
    print(f"Cleaned name: '{cleaned}'")
    initials = "".join(word[0] for word in cleaned.split())
    print(f"Initials: {initials}")
