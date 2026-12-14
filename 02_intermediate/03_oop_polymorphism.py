"""
Polymorphism: the same method name behaving differently depending on the
object it's called on -- via method overriding, and via Python's "duck
typing" (if it walks like a duck and quacks like a duck...).
"""


class Shape:
    def area(self):
        raise NotImplementedError("Subclasses must implement area()")


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2


def print_area(shape):
    # This function doesn't care WHAT shape it gets -- only that it has
    # an .area() method. That's polymorphism in action.
    print(f"{type(shape).__name__} area: {shape.area():.2f}")


# --- Duck typing: no shared base class required at all ---
class Duck:
    def sound(self):
        return "Quack!"


class Person:
    def sound(self):
        return "I'm imitating a duck!"


def make_it_talk(thing):
    # Python doesn't check the type -- it just tries to call .sound().
    # If the object "quacks" (has a sound() method), it works.
    return thing.sound()


if __name__ == "__main__":
    shapes = [Rectangle(4, 5), Circle(3)]
    for s in shapes:
        print_area(s)

    print("\nDuck typing demo:")
    for thing in [Duck(), Person()]:
        print(make_it_talk(thing))

    print("\nCalling area() on the abstract-ish base class directly fails:")
    try:
        Shape().area()
    except NotImplementedError as e:
        print(f"As expected: {e}")
