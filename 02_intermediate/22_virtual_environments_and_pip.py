"""
Virtual environments (venv) and pip: WHY every Python project should have
its own isolated environment, and how to manage it. This file explains the
commands (run them in your terminal, not inside Python) and then uses
Python itself to introspect what's currently installed.
"""

import sys
import subprocess


SHELL_COMMANDS_CHEATSHEET = """
# Create a virtual environment named "venv" in the current folder
python -m venv venv

# Activate it (Windows PowerShell)
venv\\Scripts\\Activate.ps1

# Activate it (Windows cmd.exe)
venv\\Scripts\\activate.bat

# Activate it (macOS/Linux)
source venv/bin/activate

# Once activated, your terminal prompt shows "(venv)" -- pip installs now
# go into THIS project's isolated environment, not your global Python.
pip install requests pandas

# Save installed packages so others (or future you) can recreate the environment
pip freeze > requirements.txt

# Recreate an environment from a requirements.txt on another machine
pip install -r requirements.txt

# Leave the virtual environment
deactivate
"""


def why_virtual_environments_matter():
    return (
        "Without venv, EVERY project shares one global Python install.\n"
        "Project A needing pandas==1.5 and Project B needing pandas==2.1\n"
        "cannot both be satisfied globally at the same time -- installing\n"
        "one breaks the other. A venv gives each project its OWN isolated\n"
        "set of installed packages, so this conflict simply cannot happen."
    )


def list_installed_packages():
    # Running `pip list` as a subprocess from within Python itself --
    # useful for scripts that need to check the environment programmatically.
    result = subprocess.run(
        [sys.executable, "-m", "pip", "list"],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout


if __name__ == "__main__":
    print(f"Currently running Python from: {sys.executable}")
    print("(If this path contains 'venv', you're inside a virtual environment.)")

    print("\nWhy virtual environments matter:")
    print(why_virtual_environments_matter())

    print("\nCommon commands cheat-sheet:")
    print(SHELL_COMMANDS_CHEATSHEET)

    print("Packages currently installed in THIS Python environment:")
    print(list_installed_packages())

    print("Pitfall: forgetting to activate the venv before `pip install` silently")
    print("installs into your GLOBAL Python instead -- always check your terminal")
    print("prompt shows the environment name before installing anything.")
