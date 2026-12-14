"""
Pandas Basics
-------------
Setup: pip install pandas  (also listed in requirements.txt)

Pandas gives us two core structures:
- Series: a single labeled column of data (like a dict of index -> value)
- DataFrame: a labeled 2D table (like a spreadsheet or SQL table)
"""

import pandas as pd


def series_basics():
    s = pd.Series([10, 20, 30, 40], index=["a", "b", "c", "d"])
    print("Series:\n", s)
    print("s['b']:", s["b"])
    print("s * 2:\n", s * 2)  # operations broadcast, like NumPy


def dataframe_from_scratch():
    # A DataFrame is often built from a dict of column_name -> list of values
    data = {
        "name": ["Amrit", "Riya", "Karan", "Simran", "Dev"],
        "age": [29, 34, 22, 41, 27],
        "city": ["Delhi", "Mumbai", "Delhi", "Pune", "Mumbai"],
        "salary": [65000, 82000, 45000, 91000, 58000],
    }
    df = pd.DataFrame(data)
    print("Full DataFrame:\n", df)
    print("\nShape:", df.shape)          # (rows, columns)
    print("Columns:", list(df.columns))
    print("\ndf.info():")
    df.info()
    print("\ndf.describe() [numeric summary]:\n", df.describe())
    return df


def selecting_rows_and_columns(df: pd.DataFrame):
    print("Single column (Series):\n", df["name"])
    print("\nMultiple columns (DataFrame):\n", df[["name", "city"]])

    # .loc = label-based, .iloc = position-based
    print("\nRow 0 via iloc:\n", df.iloc[0])
    print("\nRows 1-2 via iloc:\n", df.iloc[1:3])
    print("\nRow where index label == 2, via loc:\n", df.loc[2])


def filtering(df: pd.DataFrame):
    # Boolean masking, same idea as NumPy
    high_earners = df[df["salary"] > 60000]
    print("Salary > 60000:\n", high_earners)

    delhi_high_earners = df[(df["city"] == "Delhi") & (df["salary"] > 50000)]
    print("\nDelhi AND salary > 50000:\n", delhi_high_earners)

    # sort_values, groupby are the two most-used DataFrame operations
    print("\nSorted by age (desc):\n", df.sort_values("age", ascending=False))
    print("\nAverage salary by city:\n", df.groupby("city")["salary"].mean())


if __name__ == "__main__":
    print("=== series_basics ===")
    series_basics()

    print("\n=== dataframe_from_scratch ===")
    df = dataframe_from_scratch()

    print("\n=== selecting_rows_and_columns ===")
    selecting_rows_and_columns(df)

    print("\n=== filtering ===")
    filtering(df)
