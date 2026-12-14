"""
CSV (Comma-Separated Values) is the most common plain-text tabular format.
The `csv` module handles quoting/escaping edge cases correctly -- always
prefer it over manually splitting lines on commas.
"""

import csv
import os

DEMO_CSV_FILE = "temp_demo_employees.csv"


if __name__ == "__main__":
    rows = [
        ["name", "department", "salary"],
        ["Amrit", "QA", "75000"],
        ["Riya", "Engineering", "82000"],
        ["Note, with a comma", "Support", "60000"],  # tests proper quoting
    ]

    # --- Writing with the basic writer (works with plain lists) ---
    with open(DEMO_CSV_FILE, "w", newline="", encoding="utf-8") as f:
        # newline="" is required on Windows to avoid extra blank lines --
        # the csv module handles line endings itself.
        writer = csv.writer(f)
        writer.writerows(rows)

    print("Reading with the basic reader (returns plain lists):")
    with open(DEMO_CSV_FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)  # consume the header row separately
        print("  header:", header)
        for row in reader:
            print("  row:", row)

    # --- DictWriter / DictReader: work with dicts instead of positional lists ---
    dict_rows = [
        {"name": "Amrit", "department": "QA", "salary": "75000"},
        {"name": "Riya", "department": "Engineering", "salary": "82000"},
    ]

    with open(DEMO_CSV_FILE, "w", newline="", encoding="utf-8") as f:
        fieldnames = ["name", "department", "salary"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(dict_rows)

    print("\nReading with DictReader (returns dicts, keyed by header):")
    with open(DEMO_CSV_FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"  {row['name']} works in {row['department']}, earns {row['salary']}")

    print("\nPitfall 1: forgetting newline='' when opening on Windows can insert")
    print("a blank line after every row -- always pass newline='' for csv files.")

    print("\nPitfall 2: everything read from a CSV is a STRING by default --")
    print("'75000' is text, not a number, until you explicitly int()/float() it.")

    os.remove(DEMO_CSV_FILE)
