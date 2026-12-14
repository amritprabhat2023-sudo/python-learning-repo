"""
Decorators: functions that wrap other functions to add behavior (logging,
timing, access control...) without modifying the original function's code.
The `@decorator` syntax is just syntactic sugar for `func = decorator(func)`.
"""

import time
from functools import wraps


def log_calls(func):
    @wraps(func)  # preserves func.__name__/__doc__ -- see the pitfall below
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper


def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.6f}s")
        return result
    return wrapper


def repeat(times):
    """A decorator FACTORY -- a decorator that itself takes arguments."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            results = []
            for _ in range(times):
                results.append(func(*args, **kwargs))
            return results
        return wrapper
    return decorator


@log_calls
@timer
def add(a, b):
    return a + b


@repeat(times=3)
def greet(name):
    return f"Hello, {name}!"


def undecorated_example(x):
    """A plain docstring to show the @wraps pitfall."""
    return x * 2


@log_calls
def without_wraps_would_lose_this(x):
    """This docstring survives ONLY because @wraps was used inside log_calls."""
    return x * 2


if __name__ == "__main__":
    # Stacked decorators apply bottom-up: timer runs first, then log_calls wraps that.
    print(add(2, 3))

    print("\nDecorator factory (parameterized) demo:")
    print(greet("Amrit"))

    print("\n@wraps pitfall: without it, decorated functions lose their")
    print("original __name__ and __doc__, which breaks debugging/introspection.")
    print(f"Name preserved thanks to @wraps: {without_wraps_would_lose_this.__name__}")
    print(f"Docstring preserved: {without_wraps_would_lose_this.__doc__}")
