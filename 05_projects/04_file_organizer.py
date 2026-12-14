"""
File Organizer
--------------
Organizes files in a target folder into subfolders by extension
(e.g. all .txt files go into a "txt" folder, all .png into "png", etc).

SAFETY NOTE: To make this script harmless to run, it creates and organizes
its OWN throwaway demo folder ("demo_messy_folder") inside this project
directory instead of touching any of your real folders. To use it on a real
folder, change TARGET_DIR below (or pass a path in) — but be careful, file
moves are not easily undone.
"""

import os
import shutil

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
DEMO_DIR = os.path.join(PROJECT_DIR, "demo_messy_folder")


def create_demo_files():
    """Set up a fake messy folder so the script has something to organize."""
    os.makedirs(DEMO_DIR, exist_ok=True)
    sample_files = [
        "notes.txt", "report.pdf", "photo1.jpg", "photo2.jpg",
        "script.py", "data.csv", "readme.md", "invoice.pdf",
    ]
    for name in sample_files:
        path = os.path.join(DEMO_DIR, name)
        if not os.path.exists(path):
            with open(path, "w") as f:
                f.write(f"This is a placeholder file: {name}\n")
    print(f"Demo files created in: {DEMO_DIR}")


def organize_folder(target_dir: str):
    """Move every file in target_dir into a subfolder named after its extension."""
    moved_count = 0
    for entry in os.listdir(target_dir):
        full_path = os.path.join(target_dir, entry)

        if os.path.isdir(full_path):
            continue  # don't touch subfolders we may have already created

        _, ext = os.path.splitext(entry)
        ext = ext.lower().lstrip(".") or "no_extension"

        dest_folder = os.path.join(target_dir, ext)
        os.makedirs(dest_folder, exist_ok=True)

        dest_path = os.path.join(dest_folder, entry)
        shutil.move(full_path, dest_path)
        print(f"Moved: {entry} -> {ext}/{entry}")
        moved_count += 1

    print(f"\nDone. Organized {moved_count} file(s) in {target_dir}")


def cleanup_demo():
    if os.path.exists(DEMO_DIR):
        shutil.rmtree(DEMO_DIR)
        print(f"\nCleaned up demo folder: {DEMO_DIR}")


if __name__ == "__main__":
    create_demo_files()
    print("\nBefore organizing:")
    print(os.listdir(DEMO_DIR))

    organize_folder(DEMO_DIR)

    print("\nAfter organizing (now grouped into subfolders by extension):")
    print(os.listdir(DEMO_DIR))

    cleanup_demo()
    print("\nTo use this on a REAL folder: call organize_folder(r'C:\\path\\to\\folder') yourself.")
