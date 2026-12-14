"""
Context managers power the `with` statement -- guaranteeing that setup
and cleanup code (like closing a file or releasing a lock) runs even if
an exception happens in between. Two ways to build your own: a class
with __enter__/__exit__, or a generator function with @contextmanager.
"""

import time
from contextlib import contextmanager


class Timer:
    """Class-based context manager."""

    def __enter__(self):
        # Runs when entering the `with` block. Its return value is bound
        # to the `as` variable.
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        # Runs when LEAVING the block -- successfully OR due to an exception.
        self.elapsed = time.perf_counter() - self.start
        print(f"Elapsed: {self.elapsed:.6f}s")
        # Returning False (or None) means: don't suppress the exception,
        # let it propagate normally. Returning True would swallow it.
        return False


@contextmanager
def open_resource(name):
    """Generator-based context manager -- often less boilerplate than a class."""
    print(f"Opening resource: {name}")
    try:
        yield f"<{name} handle>"   # this is what `as` receives
    finally:
        # Runs on the way out, exception or not -- exactly like __exit__.
        print(f"Closing resource: {name}")


if __name__ == "__main__":
    print("Class-based context manager:")
    with Timer() as t:
        total = sum(range(1_000_000))
    print(f"(access after block: t.elapsed = {t.elapsed:.6f}s)")

    print("\nGenerator-based context manager:")
    with open_resource("database_connection") as handle:
        print(f"Using {handle}")

    print("\nContext manager cleans up even when an exception occurs:")
    try:
        with open_resource("file.txt") as handle:
            raise ValueError("something went wrong mid-use")
    except ValueError as e:
        print(f"Exception propagated as expected: {e}")
        print("(notice 'Closing resource' still printed above -- cleanup guaranteed)")

    print("\nWhy not just try/finally directly? You could -- but a context")
    print("manager packages the setup+cleanup pair for REUSE across many")
    print("call sites without repeating the try/finally boilerplate each time.")
