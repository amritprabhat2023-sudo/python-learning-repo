"""
Dunder ("double underscore") methods let your objects plug into Python's
built-in behavior: str(), repr(), ==, len(), +, and more. This is how
Python's own types (list, dict, str...) implement their behavior too.
"""


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        # Used by str(obj) and print(obj) -- meant for END USERS, readable.
        return f"({self.x}, {self.y})"

    def __repr__(self):
        # Used by repr(obj) and in the REPL/debugger -- meant for DEVELOPERS,
        # should ideally look like valid Python code that recreates the object.
        return f"Vector(x={self.x}, y={self.y})"

    def __eq__(self, other):
        # Without this, `==` compares identity (same object in memory),
        # not the values -- two "equal" vectors would compare as different.
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __len__(self):
        # Lets len(vector) work -- here we define it as taxicab distance-ish.
        return int(abs(self.x) + abs(self.y))

    def __add__(self, other):
        # Enables `vector1 + vector2` using the + operator.
        return Vector(self.x + other.x, self.y + other.y)


if __name__ == "__main__":
    v1 = Vector(2, 3)
    v2 = Vector(2, 3)
    v3 = Vector(1, 1)

    print(f"str(v1)  -> {v1}")          # calls __str__
    print(f"repr(v1) -> {v1!r}")        # calls __repr__

    print(f"v1 == v2 -> {v1 == v2}")    # True: same values (__eq__)
    print(f"v1 is v2 -> {v1 is v2}")    # False: different objects in memory

    print(f"len(v1)  -> {len(v1)}")     # calls __len__

    combined = v1 + v3                  # calls __add__
    print(f"v1 + v3  -> {combined}")

    print("\nPitfall: without __eq__, `==` would fall back to identity,")
    print("so two Vectors with identical x/y would compare as NOT equal.")
