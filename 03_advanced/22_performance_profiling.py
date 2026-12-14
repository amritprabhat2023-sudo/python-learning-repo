"""
Measuring and improving performance: the `timeit` module for precise micro-
benchmarks, and `cProfile` for finding which part of a larger program is
actually slow.
"""

import timeit
import cProfile
import pstats
import io


# ---------------------------------------------------------------------------
# 1. Why not just use time.time()?
# ---------------------------------------------------------------------------
# time.time()/time.perf_counter() work, but a single run is noisy (affected
# by other processes, cache warmup, etc). `timeit` runs code many times and
# reports a much more stable measurement -- the right tool for comparing two
# small snippets.


# ---------------------------------------------------------------------------
# 2. Comparing two ways to build a string
# ---------------------------------------------------------------------------

def build_with_concat(n: int) -> str:
    result = ""
    for i in range(n):
        result += str(i)  # creates a NEW string object on every iteration
    return result


def build_with_join(n: int) -> str:
    return "".join(str(i) for i in range(n))  # builds once, at the end


def demo_timeit_comparison() -> None:
    n = 2000
    concat_time = timeit.timeit(lambda: build_with_concat(n), number=100)
    join_time = timeit.timeit(lambda: build_with_join(n), number=100)

    print(f"string += in a loop (100 runs of n={n}): {concat_time:.4f}s")
    print(f"''.join(...)        (100 runs of n={n}): {join_time:.4f}s")
    print(f"join is about {concat_time / join_time:.1f}x faster here")


# ---------------------------------------------------------------------------
# 3. timeit from the command line (reference)
# ---------------------------------------------------------------------------
# You can also benchmark snippets without writing a script:
#
#   python -m timeit -s "x = list(range(1000))" "sorted(x)"
#
# `-s` sets up shared state once; the rest is what gets timed repeatedly.


# ---------------------------------------------------------------------------
# 4. cProfile -- finding the slow part of a bigger program
# ---------------------------------------------------------------------------
# timeit is great for comparing two known snippets. When you don't know
# WHICH function in a larger program is slow, use cProfile to see a
# breakdown of time spent in every function call.

def slow_function() -> int:
    total = 0
    for i in range(200_000):
        total += i
    return total


def fast_function() -> int:
    return sum(range(200_000))  # sum() is implemented in C -- much faster


def do_some_work() -> None:
    slow_function()
    fast_function()
    slow_function()  # called twice, on purpose, to show call counts in the report


def demo_cprofile() -> None:
    profiler = cProfile.Profile()
    profiler.enable()
    do_some_work()
    profiler.disable()

    # Format the results into a readable table, sorted by cumulative time.
    stream = io.StringIO()
    stats = pstats.Stats(profiler, stream=stream).sort_stats("cumulative")
    stats.print_stats(5)  # show top 5 entries

    print(stream.getvalue())


if __name__ == "__main__":
    print("=== timeit: comparing two implementations ===")
    demo_timeit_comparison()

    print("\n=== cProfile: profiling a larger call graph ===")
    demo_cprofile()

    print("Tip: in a real project, run `python -m cProfile -s cumulative your_script.py`")
    print("to profile the whole script from the command line without editing any code.")
