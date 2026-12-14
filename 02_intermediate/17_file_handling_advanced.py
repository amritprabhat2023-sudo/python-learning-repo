"""
Beyond a basic open()/read(): reading large files line-by-line (memory
efficient), binary mode, explicit encodings, and safe writing patterns.
This file creates and cleans up its own temporary files so it runs standalone.
"""

import os

DEMO_TEXT_FILE = "temp_demo_textfile.txt"
DEMO_BINARY_FILE = "temp_demo_binaryfile.bin"


def write_demo_files():
    # "w" = write text mode, encoding should ALWAYS be specified explicitly
    # (relying on the OS default can break your file on a different machine).
    with open(DEMO_TEXT_FILE, "w", encoding="utf-8") as f:
        for i in range(5):
            f.write(f"line number {i}\n")

    # "wb" = write BINARY mode -- for non-text data (images, serialized data...).
    with open(DEMO_BINARY_FILE, "wb") as f:
        f.write(bytes([0, 1, 2, 255, 254]))


def read_line_by_line(path):
    # Iterating a file object reads ONE LINE AT A TIME -- crucial for huge
    # files where .read() or .readlines() would try to load everything
    # into memory at once.
    with open(path, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            print(f"  line {line_number}: {line.strip()}")


def read_binary(path):
    with open(path, "rb") as f:
        data = f.read()
    print(f"  raw bytes: {list(data)}")


def append_to_file(path, text):
    # "a" = append mode -- adds to the end instead of overwriting.
    with open(path, "a", encoding="utf-8") as f:
        f.write(text + "\n")


def cleanup():
    for path in (DEMO_TEXT_FILE, DEMO_BINARY_FILE):
        if os.path.exists(path):
            os.remove(path)


if __name__ == "__main__":
    write_demo_files()

    print("Reading text file line by line:")
    read_line_by_line(DEMO_TEXT_FILE)

    print("\nAppending a new line:")
    append_to_file(DEMO_TEXT_FILE, "appended line")
    read_line_by_line(DEMO_TEXT_FILE)

    print("\nReading binary file:")
    read_binary(DEMO_BINARY_FILE)

    print("\nPitfall 1: opening a file WITHOUT `with` risks leaving it open")
    print("if an exception happens before you call .close() manually.")

    print("\nPitfall 2: mixing text mode on binary data (or vice versa) raises")
    print("UnicodeDecodeError or produces garbage -- always match the mode to the data.")
    try:
        with open(DEMO_BINARY_FILE, "r", encoding="utf-8") as f:
            f.read()
    except UnicodeDecodeError as e:
        print(f"As expected: {e}")

    cleanup()
    print("\n(temporary demo files cleaned up)")
