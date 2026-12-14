"""
Dynamic Programming (DP) intro: memoization vs. tabulation.

DP applies when a problem has (1) overlapping subproblems and (2) optimal
substructure (the answer can be built from answers to smaller versions of
itself). Two ways to implement it:
  - Memoization (top-down): normal recursion + a cache of results already computed.
  - Tabulation (bottom-up): build up an array of answers iteratively, no recursion.
"""

from functools import lru_cache


def fib_naive(n):
    """No DP: recomputes the same subproblems exponentially many times.
    O(2^n) time — try fib_naive(35) and feel it get slow.
    """
    if n <= 1:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


def fib_memoized(n, cache=None):
    """Top-down DP: same recursion as above, but a cache means each value
    of n is only ever computed once. O(n) time, O(n) space.
    """
    if cache is None:
        cache = {}
    if n in cache:
        return cache[n]
    if n <= 1:
        return n
    cache[n] = fib_memoized(n - 1, cache) + fib_memoized(n - 2, cache)
    return cache[n]


@lru_cache(maxsize=None)
def fib_lru_cache(n):
    """Same idea as fib_memoized, but using functools.lru_cache — the
    idiomatic Python way to memoize a pure function with one decorator.
    """
    if n <= 1:
        return n
    return fib_lru_cache(n - 1) + fib_lru_cache(n - 2)


def fib_tabulation(n):
    """Bottom-up DP: build the answer iteratively from the base cases up.
    O(n) time, O(1) space (we only need the last two values, not a full array).
    """
    if n <= 1:
        return n
    prev, current = 0, 1
    for _ in range(2, n + 1):
        prev, current = current, prev + current
    return current


def climbing_stairs(n):
    """You can climb 1 or 2 steps at a time — how many distinct ways to
    reach step n? This is literally Fibonacci in disguise: ways(n) =
    ways(n-1) + ways(n-2), because your last move was either a 1-step or
    a 2-step. O(n) time, O(1) space.
    """
    if n <= 2:
        return n
    prev, current = 1, 2
    for _ in range(3, n + 1):
        prev, current = current, prev + current
    return current


def coin_change_min_coins(coins, amount):
    """Minimum number of coins to make `amount`. Tabulation: dp[i] = fewest
    coins to make amount i. For each amount, try every coin and take the
    best result from a smaller amount. O(amount * len(coins)) time.
    """
    INF = float("inf")
    dp = [0] + [INF] * amount  # dp[0] = 0 coins needed to make amount 0

    for current_amount in range(1, amount + 1):
        for coin in coins:
            if coin <= current_amount and dp[current_amount - coin] + 1 < dp[current_amount]:
                dp[current_amount] = dp[current_amount - coin] + 1

    return dp[amount] if dp[amount] != INF else -1  # -1 means impossible


def longest_common_subsequence(a, b):
    """Classic 2D DP: dp[i][j] = length of LCS of a[:i] and b[:j].
    If characters match, extend the diagonal's answer by 1; otherwise take
    the best of dropping one character from either string.
    O(len(a) * len(b)) time and space.
    """
    n, m = len(a), len(b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[n][m]


if __name__ == "__main__":
    n = 20
    print(f"fib_naive({n}):", fib_naive(n))
    print(f"fib_memoized({n}):", fib_memoized(n))
    print(f"fib_lru_cache({n}):", fib_lru_cache(n))
    print(f"fib_tabulation({n}):", fib_tabulation(n))

    print("\nclimbing_stairs(5):", climbing_stairs(5))  # ways to reach step 5

    print("\ncoin_change_min_coins([1, 2, 5], amount=11):",
          coin_change_min_coins([1, 2, 5], 11))  # expected 3 (5+5+1)
    print("coin_change_min_coins([2], amount=3):",
          coin_change_min_coins([2], 3))  # expected -1 (impossible)

    print("\nlongest_common_subsequence('abcde', 'ace'):",
          longest_common_subsequence("abcde", "ace"))  # expected 3 ("ace")
