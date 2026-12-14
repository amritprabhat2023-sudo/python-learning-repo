"""
`functools` provides tools for working WITH functions themselves:
reducing a sequence to one value, pre-filling arguments (partial),
caching results (lru_cache), and overloading based on argument type
(singledispatch).
"""

import time
from functools import reduce, partial, lru_cache, wraps, singledispatch


if __name__ == "__main__":
    # --- reduce: repeatedly apply a function, accumulating a single result ---
    numbers = [1, 2, 3, 4, 5]
    total = reduce(lambda acc, x: acc + x, numbers)
    product = reduce(lambda acc, x: acc * x, numbers, 1)  # 1 = starting value
    print(f"reduce sum: {total}, reduce product: {product}")
    print("(sum()/math.prod() exist for these specific cases -- reduce is for")
    print(" custom accumulation logic that doesn't have a dedicated builtin)")

    # --- partial: create a new function with some arguments pre-filled ---
    def power(base, exponent):
        return base ** exponent

    square = partial(power, exponent=2)
    cube = partial(power, exponent=3)
    print(f"\npartial: square(5)={square(5)}, cube(5)={cube(5)}")

    # --- lru_cache: automatically memoizes (caches) a function's return values ---
    @lru_cache(maxsize=None)
    def slow_fibonacci(n):
        if n < 2:
            return n
        return slow_fibonacci(n - 1) + slow_fibonacci(n - 2)

    start = time.perf_counter()
    result = slow_fibonacci(30)
    first_call_time = time.perf_counter() - start

    start = time.perf_counter()
    result_again = slow_fibonacci(30)  # instant -- served from cache
    cached_call_time = time.perf_counter() - start

    print(f"\nlru_cache: fib(30)={result}")
    print(f"  first call: {first_call_time:.6f}s, cached call: {cached_call_time:.8f}s")
    print(f"  cache info: {slow_fibonacci.cache_info()}")

    # --- singledispatch: different behavior based on the FIRST argument's type ---
    @singledispatch
    def describe(value):
        return f"Some generic value: {value}"

    @describe.register
    def _(value: int):
        return f"An integer: {value}"

    @describe.register
    def _(value: list):
        return f"A list with {len(value)} items"

    print("\nsingledispatch:")
    print(" ", describe(42))
    print(" ", describe([1, 2, 3]))
    print(" ", describe("hello"))  # falls back to the generic version

    print("\nPitfall: lru_cache requires arguments to be HASHABLE -- calling a")
    print("cached function with a list or dict argument raises TypeError.")
    try:
        @lru_cache
        def bad_cache_use(items):
            return sum(items)
        bad_cache_use([1, 2, 3])
    except TypeError as e:
        print(f"  As expected: {e}")
