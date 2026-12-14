"""
Generator functions use `yield` instead of `return` to produce values
one at a time, lazily, pausing their state between calls -- ideal for
large or infinite sequences where building a full list would waste memory.
"""

import sys


def countdown(n):
    print("  (generator started)")
    while n > 0:
        yield n              # pauses here, returns n, resumes on next()
        n -= 1
    print("  (generator finished)")


def fibonacci():
    # An INFINITE generator -- would be impossible as a plain list.
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def read_lines_lazily(lines):
    # Simulates processing a huge log file one line at a time instead of
    # loading the whole file into memory with .readlines().
    for line in lines:
        yield line.strip().upper()


if __name__ == "__main__":
    print("Countdown generator:")
    gen = countdown(3)
    print(next(gen))   # 3 -- runs until the first yield
    print(next(gen))   # 2 -- resumes right after the yield
    print(next(gen))   # 1
    try:
        next(gen)       # loop ends, "finished" prints, then StopIteration
    except StopIteration:
        print("  (StopIteration raised -- generator is exhausted)")

    print("\nUsing a generator in a for-loop (handles StopIteration for you):")
    for value in countdown(3):
        print(value)

    print("\nInfinite generator, only take first 5 with itertools-style slicing:")
    fib = fibonacci()
    first_five = [next(fib) for _ in range(5)]
    print(first_five)

    print("\nMemory comparison: list vs generator for the same range")
    list_version = [x for x in range(100_000)]
    gen_version = (x for x in range(100_000))
    print(f"list size in memory:      {sys.getsizeof(list_version):,} bytes")
    print(f"generator size in memory: {sys.getsizeof(gen_version):,} bytes")

    print("\nLazy line processing demo:")
    fake_file = ["  hello\n", "  world\n"]
    for processed in read_lines_lazily(fake_file):
        print(processed)
