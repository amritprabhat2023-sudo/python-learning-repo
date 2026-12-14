"""
pathlib.Path is the modern, object-oriented way to work with filesystem
paths -- preferred over the older os.path (which uses plain strings and
separate functions for every operation).
"""

import os
from pathlib import Path


if __name__ == "__main__":
    # --- Creating a Path object ---
    p = Path("subdir") / "data" / "file.txt"  # `/` is OVERLOADED to join paths!
    print(f"Path built with /: {p}")

    # --- Old way (os.path) for comparison ---
    old_style = os.path.join("subdir", "data", "file.txt")
    print(f"Same thing with os.path.join: {old_style}")

    # --- Useful properties, no function calls needed ---
    print(f"\nname (filename only):     {p.name}")
    print(f"stem (name w/o extension): {p.stem}")
    print(f"suffix (extension):        {p.suffix}")
    print(f"parent (containing dir):   {p.parent}")
    print(f"parts (each segment):      {p.parts}")

    # --- Absolute path and current working directory ---
    cwd = Path.cwd()
    print(f"\nCurrent working directory: {cwd}")
    print(f"Absolute version of p: {(cwd / p)}")

    # --- Checking existence / type without try/except ---
    print(f"\nDoes '{p}' exist? {p.exists()}")
    print(f"Is cwd a directory? {cwd.is_dir()}")

    # --- Creating directories and files (demo, then cleanup) ---
    demo_dir = Path("temp_pathlib_demo")
    demo_dir.mkdir(exist_ok=True)  # exist_ok=True avoids an error if it's already there
    demo_file = demo_dir / "note.txt"
    demo_file.write_text("created via pathlib", encoding="utf-8")
    print(f"\nCreated: {demo_file}, contents: '{demo_file.read_text(encoding='utf-8')}'")

    # --- Listing files matching a pattern ---
    matches = list(demo_dir.glob("*.txt"))
    print(f"Files matching '*.txt' in {demo_dir}: {matches}")

    # cleanup
    demo_file.unlink()
    demo_dir.rmdir()
    print(f"\n(cleaned up {demo_dir})")

    print("\nWhy prefer pathlib over os.path?")
    print("- Reads more naturally: path / 'sub' / 'file.txt' vs nested os.path.join()")
    print("- Path objects carry useful METHODS (.exists(), .read_text(), .glob())")
    print("- Cross-platform: pathlib handles Windows '\\\\' vs Unix '/' automatically")
