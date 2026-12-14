"""
The iterator protocol: how `for x in something` actually works under the
hood via __iter__ and __next__. Generators (previous file) are actually
a shortcut for building objects that follow this exact protocol.
"""


class CountUp:
    """A custom iterable+iterator that counts from `start` to `end`."""

    def __init__(self, start, end):
        self.current = start
        self.end = end

    def __iter__(self):
        # __iter__ must return an object with __next__ -- here, itself.
        return self

    def __next__(self):
        if self.current > self.end:
            raise StopIteration  # this is EXACTLY what ends a for-loop
        value = self.current
        self.current += 1
        return value


class Fibonacci:
    """Separating the ITERABLE from the ITERATOR -- a more reusable pattern."""

    def __init__(self, count):
        self.count = count

    def __iter__(self):
        # Returns a FRESH iterator every time -- so the same Fibonacci object
        # can be looped over multiple times, unlike CountUp above.
        return FibonacciIterator(self.count)


class FibonacciIterator:
    def __init__(self, count):
        self.count = count
        self.a, self.b = 0, 1
        self.produced = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.produced >= self.count:
            raise StopIteration
        value = self.a
        self.a, self.b = self.b, self.a + self.b
        self.produced += 1
        return value


if __name__ == "__main__":
    print("Custom iterator (CountUp) used in a for-loop:")
    for n in CountUp(1, 5):
        print(n, end=" ")
    print()

    print("\nManually driving the iterator protocol (what `for` does for you):")
    it = iter(CountUp(1, 3))
    while True:
        try:
            print(next(it))
        except StopIteration:
            break

    print("\nReusable iterable (Fibonacci) -- can be looped over twice:")
    fib = Fibonacci(5)
    print("First loop: ", list(fib))
    print("Second loop:", list(fib))  # works again -- fresh iterator each time

    print("\nPitfall: if __iter__ returns `self` (like CountUp), the object")
    print("becomes single-use -- looping over it twice gives an empty result")
    print("the second time, because `self.current` was already exhausted.")
    reused = CountUp(1, 3)
    print("First loop: ", list(reused))
    print("Second loop:", list(reused), "<- empty! state was already consumed")
