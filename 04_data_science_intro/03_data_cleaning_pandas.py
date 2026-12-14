"""
Data Cleaning with Pandas
-------------------------
Setup: pip install pandas numpy  (also listed in requirements.txt)

Real-world data is messy: missing values, wrong types, duplicate rows,
inconsistent column names. This file walks through the standard cleanup
steps you'll use on almost every dataset.
"""

import numpy as np
import pandas as pd


def make_messy_dataframe() -> pd.DataFrame:
    data = {
        "Full Name": ["Amrit Prabhat", "Riya Sharma", None, "Dev Kumar", "Dev Kumar"],
        "Age": ["29", "34", "22", None, "27"],       # ages stored as strings, one missing
        "City": ["Delhi", "Mumbai", "Delhi", "Pune", "Pune"],
        "Salary": [65000, np.nan, 45000, 91000, 91000],
    }
    return pd.DataFrame(data)


def inspect_missing_values(df: pd.DataFrame):
    print("Raw data:\n", df)
    print("\nMissing values per column:\n", df.isna().sum())


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Drop rows where the name itself is missing — can't use that record at all
    df = df.dropna(subset=["Full Name"])

    # Fill missing Age with the column's median age (a common, defensible default)
    # Age is currently text, so convert first, then fill NaNs with median.
    df["Age"] = pd.to_numeric(df["Age"], errors="coerce")  # non-numbers become NaN
    df["Age"] = df["Age"].fillna(df["Age"].median())

    # Fill missing Salary with 0, to make clear it's "unknown" rather than
    # silently guessing (fillna strategy is a judgment call per column).
    df["Salary"] = df["Salary"].fillna(0)

    print("\nAfter handling missing values:\n", df)
    return df


def fix_dtypes_and_names(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Rename columns to a consistent snake_case convention
    df = df.rename(columns={"Full Name": "full_name", "Age": "age", "City": "city", "Salary": "salary"})

    # Ensure correct dtypes (Age should be an integer, not a float, once no NaNs remain)
    df["age"] = df["age"].astype(int)
    df["salary"] = df["salary"].astype(int)

    print("\nAfter renaming + dtype fixes:")
    df.info()
    print(df)
    return df


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    print("\nDuplicate rows (by full_name):\n", df[df.duplicated(subset=["full_name"], keep=False)])

    # keep="first" -> keep the first occurrence, drop the rest
    df = df.drop_duplicates(subset=["full_name"], keep="first")
    print("\nAfter dropping duplicates:\n", df)
    return df


if __name__ == "__main__":
    df = make_messy_dataframe()
    inspect_missing_values(df)
    df = handle_missing_values(df)
    df = fix_dtypes_and_names(df)
    df = remove_duplicates(df)
    print("\nFinal cleaned DataFrame:\n", df.reset_index(drop=True))
