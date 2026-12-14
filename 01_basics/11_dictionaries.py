"""
Dictionaries: key-value pairs. Covers creation, accessing, common methods,
and nested dictionaries.
"""

student = {"name": "Kabir", "age": 21, "course": "Physics"}

# --- Accessing values ---
print(student["name"])          # direct access -- raises KeyError if key missing
print(student.get("age"))       # safer -- returns None (or a default) if key missing
print(student.get("grade", "N/A"))  # custom default value

# --- Adding / updating (same syntax) ---
student["age"] = 22             # update existing key
student["email"] = "kabir@example.com"  # add new key
print(student)

# --- Removing ---
removed_value = student.pop("email")   # removes key and returns its value
print(removed_value, student)
del student["course"]                   # removes key, no return value
print(student)

# --- Iterating ---
student = {"name": "Kabir", "age": 22, "course": "Physics"}
for key in student:               # iterating a dict directly gives you the KEYS
    print(key)
for key, value in student.items():  # .items() gives (key, value) pairs
    print(f"{key} -> {value}")
for value in student.values():      # just the values
    print(value)

# --- Membership check is on KEYS by default ---
print("name" in student)     # True
print("Kabir" in student)    # False -- checks keys, not values

# --- Nested dictionaries -- very common for structured/JSON-like data ---
company = {
    "name": "TechCorp",
    "address": {"city": "Bengaluru", "pincode": "560001"},
    "employees": [{"name": "Asha", "role": "Engineer"}, {"name": "Vik", "role": "Designer"}],
}
print(company["address"]["city"])            # drill into a nested dict
print(company["employees"][0]["name"])       # drill into a list inside a dict

# --- Useful dict-building patterns ---
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
word_count = {}
for w in words:
    word_count[w] = word_count.get(w, 0) + 1   # classic "counting" pattern
print(word_count)

# Dict comprehension -- concise way to build a dict.
squares = {n: n ** 2 for n in range(1, 6)}
print(squares)

# GOTCHA: dict keys must be hashable (immutable) -- so lists can't be keys,
# but tuples and strings can be (see 09_tuples.py for why).


if __name__ == "__main__":
    print("--- Running 11_dictionaries.py ---")
    inventory = {"pen": 50, "notebook": 30, "eraser": 100}
    inventory["pen"] -= 5  # sold 5 pens
    for item, qty in inventory.items():
        print(f"{item}: {qty} left")
