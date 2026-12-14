"""
NumPy Basics
------------
Setup: pip install numpy  (also listed in requirements.txt)

NumPy gives us the `ndarray` — a fixed-type, contiguous array that supports
vectorized math. This is the foundation almost every data-science and ML
library (pandas, scikit-learn, PyTorch) is built on top of.
"""

import time
import numpy as np


def creating_arrays():
    # From a Python list
    a = np.array([1, 2, 3, 4, 5])
    # 2D array (matrix) from a list of lists
    b = np.array([[1, 2, 3], [4, 5, 6]])
    # Convenience constructors
    zeros = np.zeros((2, 3))       # 2x3 matrix of 0.0
    ones = np.ones((3,))           # vector of 1.0
    rng = np.arange(0, 10, 2)      # like range(), but returns an array
    lin = np.linspace(0, 1, 5)     # 5 evenly spaced points between 0 and 1

    print("a:", a)
    print("b (2D):\n", b)
    print("zeros:\n", zeros)
    print("ones:", ones)
    print("arange:", rng)
    print("linspace:", lin)
    print("shape of b:", b.shape, "| dtype:", b.dtype)


def indexing_and_slicing():
    a = np.array([10, 20, 30, 40, 50])
    print("a[1]:", a[1])
    print("a[1:4]:", a[1:4])       # slice, exclusive of index 4
    print("a[-1]:", a[-1])         # last element

    b = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    print("b[1, 2]:", b[1, 2])     # row 1, col 2 -> 6
    print("b[:, 0]:", b[:, 0])     # first column -> [1, 4, 7]
    print("b[0, :]:", b[0, :])     # first row -> [1, 2, 3]

    # Boolean masking: a very common NumPy idiom
    mask = a > 20
    print("mask:", mask)
    print("a[mask]:", a[mask])     # only the values greater than 20


def reshaping():
    a = np.arange(12)               # [0, 1, ..., 11]
    reshaped = a.reshape(3, 4)      # same data, viewed as 3 rows x 4 cols
    flattened = reshaped.flatten()  # back to 1D (a copy)
    transposed = reshaped.T         # swap rows/columns

    print("original:", a)
    print("reshaped (3x4):\n", reshaped)
    print("flattened:", flattened)
    print("transposed:\n", transposed)


def vectorization_vs_loop():
    """
    The whole point of NumPy: replace slow Python-level loops with fast,
    compiled, vectorized operations on whole arrays at once.
    """
    n = 2_000_000
    data = np.arange(n, dtype=np.float64)

    # Slow way: a Python for-loop
    start = time.perf_counter()
    result_loop = [x * 2 for x in data[:200_000]]  # smaller slice, loops are slow
    loop_time = time.perf_counter() - start

    # Fast way: vectorized NumPy operation on the full array
    start = time.perf_counter()
    result_vec = data * 2
    vec_time = time.perf_counter() - start

    print(f"Python loop over 200k elements: {loop_time:.5f}s")
    print(f"NumPy vectorized over 2M elements: {vec_time:.5f}s")
    print("-> vectorized code processed 10x more data, much faster.")

    # Other common vectorized math
    print("sum:", data[:5].sum(), "mean:", data[:5].mean(), "std:", data[:5].std())
    print("elementwise add:", np.array([1, 2, 3]) + np.array([10, 20, 30]))


if __name__ == "__main__":
    print("=== creating_arrays ===")
    creating_arrays()
    print("\n=== indexing_and_slicing ===")
    indexing_and_slicing()
    print("\n=== reshaping ===")
    reshaping()
    print("\n=== vectorization_vs_loop ===")
    vectorization_vs_loop()
