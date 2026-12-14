"""
Recursion: a function that calls itself. Covers the base case, the
recursive case, and classic factorial/fibonacci examples.
"""

# Every recursive function needs:
# 1. A BASE CASE -- a condition where it stops calling itself (otherwise: infinite recursion -> crash).
# 2. A RECURSIVE CASE -- where it calls itself with a "smaller" version of the problem.

def factorial(n):
    if n == 0 or n == 1:   # base case
        return 1
    return n * factorial(n - 1)  # recursive case: n! = n * (n-1)!

print(factorial(5))  # 5*4*3*2*1 = 120

# Tracing factorial(4):
#   factorial(4) = 4 * factorial(3)
#                = 4 * (3 * factorial(2))
#                = 4 * (3 * (2 * factorial(1)))
#                = 4 * (3 * (2 * 1))
#                = 24

def fibonacci(n):
    """Returns the nth Fibonacci number (0, 1, 1, 2, 3, 5, 8, 13, ...)."""
    if n <= 1:             # base case
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)  # recursive case

for i in range(8):
    print(fibonacci(i), end=" ")
print()

# GOTCHA: naive recursive fibonacci is VERY slow for large n because it
# recomputes the same values over and over (exponential time complexity).
# fibonacci(35) would take several seconds. Two common fixes:

# Fix 1: memoization (cache results you've already computed)
def fibonacci_memo(n, cache={}):
    if n in cache:
        return cache[n]
    if n <= 1:
        return n
    cache[n] = fibonacci_memo(n - 1, cache) + fibonacci_memo(n - 2, cache)
    return cache[n]

print(fibonacci_memo(30))  # instant, vs. fibonacci(30) being noticeably slow

# Fix 2: just use a loop instead (often simpler for this kind of problem)
def fibonacci_iterative(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

print(fibonacci_iterative(30))

# Python also has a recursion depth limit (default ~1000) to prevent a
# runaway recursive function from crashing your whole program silently.
import sys
print("Recursion limit:", sys.getrecursionlimit())


if __name__ == "__main__":
    print("--- Running 19_recursion.py ---")

    def sum_digits(n):
        if n < 10:               # base case: single digit
            return n
        return n % 10 + sum_digits(n // 10)  # last digit + recurse on the rest

    print(f"Sum of digits of 12345: {sum_digits(12345)}")
