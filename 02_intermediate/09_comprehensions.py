"""
Comprehensions: compact syntax for building lists, dicts, and sets from
an iterable in a single expression, instead of writing a manual for-loop
with .append(). Also covers generator expressions (lazy, memory-friendly).
"""


if __name__ == "__main__":
    numbers = range(1, 11)

    # --- List comprehension ---
    # Equivalent manual loop:
    #   squares = []
    #   for n in numbers:
    #       squares.append(n ** 2)
    squares = [n ** 2 for n in numbers]
    print("Squares:", squares)

    # With a filter condition (only even numbers)
    even_squares = [n ** 2 for n in numbers if n % 2 == 0]
    print("Even squares:", even_squares)

    # --- Nested comprehension: flatten a matrix ---
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flat = [value for row in matrix for value in row]
    print("Flattened matrix:", flat)

    # --- Dict comprehension ---
    word_lengths = {word: len(word) for word in ["apple", "kiwi", "banana"]}
    print("Word lengths:", word_lengths)

    # --- Set comprehension (automatically removes duplicates) ---
    unique_remainders = {n % 3 for n in numbers}
    print("Unique remainders mod 3:", unique_remainders)

    # --- Generator expression: like a list comprehension, but LAZY ---
    # Uses () instead of [] -- values are computed one at a time, on demand,
    # instead of building the entire list in memory upfront.
    gen = (n ** 2 for n in numbers)
    print("Generator object (not yet computed):", gen)
    print("Consumed lazily via sum():", sum(gen))

    print("\nPitfall 1: a generator expression can only be consumed ONCE.")
    gen2 = (n for n in range(3))
    print("First pass:", list(gen2))
    print("Second pass (already exhausted):", list(gen2))  # -> []

    print("\nPitfall 2: overly nested/complex comprehensions hurt readability.")
    print("If it needs more than 2 levels or an if/else inside, use a real for-loop.")
