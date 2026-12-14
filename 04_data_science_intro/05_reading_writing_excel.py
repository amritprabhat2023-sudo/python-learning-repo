"""
Reading and Writing Excel Files with Pandas
--------------------------------------------
Setup: pip install pandas openpyxl  (also listed in requirements.txt)
       openpyxl is the engine pandas uses under the hood for .xlsx files.

This is one of the most common real-world pandas tasks: someone hands you
(or wants) an Excel file instead of a CSV or database table.
"""

import os

import pandas as pd

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
EXCEL_PATH = os.path.join(OUTPUT_DIR, "sample_employees.xlsx")


def create_dataframe() -> pd.DataFrame:
    data = {
        "employee_id": [101, 102, 103, 104],
        "name": ["Amrit", "Riya", "Karan", "Simran"],
        "department": ["Engineering", "Sales", "Engineering", "HR"],
        "salary": [65000, 82000, 45000, 91000],
    }
    return pd.DataFrame(data)


def write_to_excel(df: pd.DataFrame):
    # A single-sheet write
    df.to_excel(EXCEL_PATH, sheet_name="Employees", index=False, engine="openpyxl")
    print(f"Wrote DataFrame -> {EXCEL_PATH}")

    # Writing multiple sheets to the same file needs an ExcelWriter
    summary = df.groupby("department")["salary"].mean().reset_index()
    summary.columns = ["department", "avg_salary"]

    with pd.ExcelWriter(EXCEL_PATH, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Employees", index=False)
        summary.to_excel(writer, sheet_name="Summary", index=False)
    print("Added a second 'Summary' sheet to the same file.")


def read_from_excel():
    # Read the first sheet by default
    df = pd.read_excel(EXCEL_PATH, sheet_name="Employees", engine="openpyxl")
    print("\nRead back 'Employees' sheet:\n", df)

    # Read a specific sheet by name
    summary = pd.read_excel(EXCEL_PATH, sheet_name="Summary", engine="openpyxl")
    print("\nRead back 'Summary' sheet:\n", summary)

    # sheet_name=None reads ALL sheets into a dict of {sheet_name: DataFrame}
    all_sheets = pd.read_excel(EXCEL_PATH, sheet_name=None, engine="openpyxl")
    print("\nSheet names found in file:", list(all_sheets.keys()))


def cleanup():
    """Remove the sample file so re-running this script starts fresh."""
    if os.path.exists(EXCEL_PATH):
        os.remove(EXCEL_PATH)
        print(f"\nCleaned up {EXCEL_PATH}")


if __name__ == "__main__":
    df = create_dataframe()
    write_to_excel(df)
    read_from_excel()
    cleanup()
