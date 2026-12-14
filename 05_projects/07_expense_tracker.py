"""
CLI Expense Tracker
--------------------
Tracks expenses (date, category, amount) in a local CSV file
(expenses.csv, created in this folder) using the built-in `csv` module,
plus a summary command that totals spend by category.
"""

import csv
import os
from datetime import date

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.csv")
FIELDNAMES = ["date", "category", "amount", "note"]


def ensure_file_exists():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()


def add_expense(expense_date: str, category: str, amount: float, note: str = ""):
    ensure_file_exists()
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writerow({"date": expense_date, "category": category, "amount": amount, "note": note})


def read_expenses() -> list[dict]:
    ensure_file_exists()
    with open(DATA_FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def summarize_by_category(expenses: list[dict]) -> dict[str, float]:
    totals: dict[str, float] = {}
    for row in expenses:
        cat = row["category"]
        totals[cat] = totals.get(cat, 0.0) + float(row["amount"])
    return totals


def print_expenses(expenses: list[dict]):
    if not expenses:
        print("(no expenses recorded yet)")
        return
    for row in expenses:
        note = f" ({row['note']})" if row["note"] else ""
        print(f"{row['date']} | {row['category']:<12} | {float(row['amount']):>8.2f}{note}")


def reset_data_file():
    """Start fresh so re-running this demo produces consistent output."""
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)


if __name__ == "__main__":
    reset_data_file()

    print("=== Adding sample expenses ===")
    today = date.today().isoformat()
    add_expense(today, "Food", 450.0, "lunch with team")
    add_expense(today, "Transport", 120.0, "cab")
    add_expense(today, "Food", 200.0, "groceries")
    add_expense(today, "Entertainment", 600.0, "movie tickets")

    expenses = read_expenses()
    print("\nAll expenses:")
    print_expenses(expenses)

    print("\nTotals by category:")
    for category, total in summarize_by_category(expenses).items():
        print(f"  {category}: {total:.2f}")

    print(f"\nGrand total: {sum(float(e['amount']) for e in expenses):.2f}")
    print(f"\nData persisted at: {DATA_FILE}")
