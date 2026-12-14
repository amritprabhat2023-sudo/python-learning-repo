"""
Object-Oriented Programming basics: defining a class, __init__, instance
attributes, instance methods, and creating multiple independent objects.
"""


class Dog:
    # Class attribute: shared by ALL instances unless overridden per-instance.
    species = "Canis familiaris"

    def __init__(self, name, age):
        # __init__ runs automatically when you call Dog(...).
        # These become INSTANCE attributes -- each object gets its own copy.
        self.name = name
        self.age = age
        self.tricks = []  # every dog starts with an empty trick list

    def bark(self):
        # Instance methods always take `self` as the first parameter --
        # that's how Python knows WHICH object's data to use.
        return f"{self.name} says Woof!"

    def add_trick(self, trick):
        self.tricks.append(trick)

    def describe(self):
        trick_text = ", ".join(self.tricks) if self.tricks else "no tricks yet"
        return f"{self.name} is {self.age} years old and knows: {trick_text}"


def common_pitfall_mutable_default():
    """
    Pitfall: never use a mutable object (list/dict) as a default argument
    value in a method signature -- it gets created ONCE and shared across
    every call/instance, causing hard-to-find bugs.
    """

    class Buggy:
        def __init__(self, items=[]):  # BAD: shared list across instances
            self.items = items

    a = Buggy()
    a.items.append("x")
    b = Buggy()
    # b.items now ALSO contains "x" even though we never touched b directly!
    return b.items  # -> ['x']  <-- surprising and wrong


if __name__ == "__main__":
    rex = Dog("Rex", 3)
    bella = Dog("Bella", 5)

    print(rex.bark())
    print(bella.bark())

    rex.add_trick("sit")
    rex.add_trick("roll over")
    bella.add_trick("fetch")

    # Each object keeps its OWN state -- rex's tricks don't leak into bella.
    print(rex.describe())
    print(bella.describe())

    print(f"Species (class attribute, shared): {Dog.species}")

    print("\nMutable default argument pitfall demo:")
    print("bella-equivalent got:", common_pitfall_mutable_default())
