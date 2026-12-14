"""
Recursion & Backtracking beyond the basics.

Backtracking = recursion + "undo the choice and try the next option."
The pattern is always: choose -> explore -> un-choose. It's how you
systematically generate all permutations/subsets or solve constraint
puzzles like N-Queens without checking every possibility blindly.
"""


def permutations(elements):
    """Generate all orderings of a list. O(n!) results, so this is only
    practical for small inputs — a great illustration of factorial growth.
    """
    if len(elements) <= 1:
        return [elements]

    result = []
    for i in range(len(elements)):
        current = elements[i]
        remaining = elements[:i] + elements[i + 1:]  # choose current, remove it
        for perm in permutations(remaining):         # explore
            result.append([current] + perm)
    return result


def subsets(elements):
    """Generate the power set (all 2^n subsets), including the empty set
    and the full set. Backtracking pattern: for each element, either
    include it or don't.
    """
    result = []

    def backtrack(start, current):
        result.append(current.copy())  # every partial state is a valid subset
        for i in range(start, len(elements)):
            current.append(elements[i])       # choose
            backtrack(i + 1, current)         # explore
            current.pop()                     # un-choose (the key backtracking step)

    backtrack(0, [])
    return result


def subset_sum_exists(nums, target):
    """Backtracking with pruning: try including/excluding each number,
    stop exploring a branch early if it can't possibly reach the target
    (here we prune once the remaining target goes negative for positive nums).
    """
    def backtrack(index, remaining):
        if remaining == 0:
            return True
        if index >= len(nums) or remaining < 0:
            return False
        # Choice 1: include nums[index]. Choice 2: skip it.
        return (backtrack(index + 1, remaining - nums[index]) or
                backtrack(index + 1, remaining))

    return backtrack(0, target)


def solve_n_queens(n):
    """Place n queens on an n x n board so none attack each other.
    Classic backtracking: place a queen row by row, backtrack when a
    placement leads to a conflict. Small n (4-8) keeps this fast enough
    to run instantly despite exponential worst-case complexity.
    """
    solutions = []
    columns = set()
    diagonals = set()      # row - col is constant along a "\" diagonal
    anti_diagonals = set()  # row + col is constant along a "/" diagonal
    board = [["." for _ in range(n)] for _ in range(n)]

    def backtrack(row):
        if row == n:
            solutions.append(["".join(r) for r in board])
            return

        for col in range(n):
            if col in columns or (row - col) in diagonals or (row + col) in anti_diagonals:
                continue  # this square is under attack, prune this branch

            # Choose: place the queen and record the constraint.
            columns.add(col)
            diagonals.add(row - col)
            anti_diagonals.add(row + col)
            board[row][col] = "Q"

            backtrack(row + 1)  # explore

            # Un-choose: remove the queen and its constraints before trying next col.
            columns.remove(col)
            diagonals.remove(row - col)
            anti_diagonals.remove(row + col)
            board[row][col] = "."

    backtrack(0)
    return solutions


if __name__ == "__main__":
    print("permutations([1, 2, 3]):")
    for p in permutations([1, 2, 3]):
        print(" ", p)

    print("\nsubsets([1, 2, 3]):")
    for s in subsets([1, 2, 3]):
        print(" ", s)

    print("\nsubset_sum_exists([3, 34, 4, 12, 5, 2], target=9):",
          subset_sum_exists([3, 34, 4, 12, 5, 2], 9))
    print("subset_sum_exists([1, 2, 5], target=4):",
          subset_sum_exists([1, 2, 5], 4))

    n = 4
    all_solutions = solve_n_queens(n)
    print(f"\nN-Queens for n={n}: found {len(all_solutions)} solution(s). First one:")
    for row in all_solutions[0]:
        print(" ", row)
