"""
The `sqlite3` module: a full SQL database built into the Python standard
library, no server or installation needed. This demo uses an IN-MEMORY
database (":memory:") so the file is fully self-contained and leaves
nothing on disk.
"""

import sqlite3


# ---------------------------------------------------------------------------
# 1. Connecting and creating a table
# ---------------------------------------------------------------------------

def create_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")  # use "mydata.db" instead for a real file
    conn.row_factory = sqlite3.Row       # lets us access columns by name later
    return conn


def create_table(conn: sqlite3.Connection) -> None:
    conn.execute("""
        CREATE TABLE students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            grade INTEGER NOT NULL
        )
    """)
    conn.commit()


# ---------------------------------------------------------------------------
# 2. Create (INSERT) -- always use placeholders, never string-format SQL!
# ---------------------------------------------------------------------------
# Building SQL with f-strings/`.format()`/`%` is how SQL injection
# vulnerabilities happen. The `?` placeholder lets sqlite3 safely escape
# values for you.

def add_student(conn: sqlite3.Connection, name: str, grade: int) -> int:
    cursor = conn.execute(
        "INSERT INTO students (name, grade) VALUES (?, ?)",
        (name, grade),
    )
    conn.commit()
    return cursor.lastrowid


# ---------------------------------------------------------------------------
# 3. Read (SELECT)
# ---------------------------------------------------------------------------

def get_all_students(conn: sqlite3.Connection):
    cursor = conn.execute("SELECT id, name, grade FROM students ORDER BY name")
    return cursor.fetchall()  # list of sqlite3.Row objects


def get_student_by_id(conn: sqlite3.Connection, student_id: int):
    cursor = conn.execute("SELECT id, name, grade FROM students WHERE id = ?", (student_id,))
    return cursor.fetchone()  # a single Row, or None


# ---------------------------------------------------------------------------
# 4. Update
# ---------------------------------------------------------------------------

def update_student_grade(conn: sqlite3.Connection, student_id: int, new_grade: int) -> None:
    conn.execute("UPDATE students SET grade = ? WHERE id = ?", (new_grade, student_id))
    conn.commit()


# ---------------------------------------------------------------------------
# 5. Delete
# ---------------------------------------------------------------------------

def delete_student(conn: sqlite3.Connection, student_id: int) -> None:
    conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()


# ---------------------------------------------------------------------------
# 6. Putting it all together
# ---------------------------------------------------------------------------

def main() -> None:
    conn = create_connection()
    create_table(conn)

    alice_id = add_student(conn, "Alice", 9)
    bob_id = add_student(conn, "Bob", 10)
    add_student(conn, "Carol", 9)

    print("All students after inserts:")
    for row in get_all_students(conn):
        print(f"  id={row['id']}, name={row['name']}, grade={row['grade']}")

    print(f"\nLooking up student id={alice_id}:")
    alice = get_student_by_id(conn, alice_id)
    print(f"  {dict(alice)}")

    print(f"\nUpdating Bob's grade to 11...")
    update_student_grade(conn, bob_id, 11)
    print(f"  Bob now: {dict(get_student_by_id(conn, bob_id))}")

    print(f"\nDeleting Carol...")
    carol = [r for r in get_all_students(conn) if r["name"] == "Carol"][0]
    delete_student(conn, carol["id"])

    print("\nAll students after delete:")
    for row in get_all_students(conn):
        print(f"  id={row['id']}, name={row['name']}, grade={row['grade']}")

    conn.close()


if __name__ == "__main__":
    main()
    print("\nTo persist data across runs, replace ':memory:' with a filename, e.g. sqlite3.connect('school.db')")
