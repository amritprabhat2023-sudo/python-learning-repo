"""
Inheritance: creating a child class that reuses and extends a parent class,
using super() to call the parent's implementation, and overriding methods.
"""


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."

    def info(self):
        return f"I am {self.name}, a {type(self).__name__}."


class Cat(Animal):
    def __init__(self, name, indoor=True):
        # super() gives access to the parent class's methods.
        # This calls Animal.__init__ so we don't duplicate that logic.
        super().__init__(name)
        self.indoor = indoor

    def speak(self):
        # Overriding: Cat has its OWN version of speak(), replacing Animal's.
        return f"{self.name} says Meow!"


class Robot(Animal):
    # Robot doesn't override speak() -> it inherits Animal.speak() as-is.
    pass


def pitfall_forgetting_super():
    """
    Pitfall: if a subclass defines __init__ but forgets to call super().__init__(),
    the parent's setup code never runs, and inherited attributes may be missing.
    """

    class BrokenCat(Animal):
        def __init__(self, name):
            self.extra = "toy"  # forgot super().__init__(name)!

    bc = BrokenCat("Ghost")
    try:
        bc.speak()  # Animal.speak() needs self.name -> AttributeError
    except AttributeError as e:
        return f"Broke as expected: {e}"


if __name__ == "__main__":
    whiskers = Cat("Whiskers")
    wall_e = Robot("Wall-E")

    print(whiskers.speak())   # Cat's own overridden version
    print(wall_e.speak())     # inherited from Animal, unchanged
    print(whiskers.info())    # inherited from Animal, uses type(self).__name__
    print(wall_e.info())

    print(f"Whiskers is indoor: {whiskers.indoor}")

    print("\nForgetting super().__init__() pitfall:")
    print(pitfall_forgetting_super())
