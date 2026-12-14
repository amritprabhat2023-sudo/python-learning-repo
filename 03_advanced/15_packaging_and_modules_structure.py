"""
Package structure and imports: how Python projects are organized into
modules and packages, `__init__.py`, and absolute vs relative imports.

This file explains the concepts with comments and a simulated example
(since creating real sub-packages would mean extra files outside this one) --
read the comments carefully, they matter more than the runnable part here.
"""

import sys
import types


# ---------------------------------------------------------------------------
# 1. Module vs package vs distribution
# ---------------------------------------------------------------------------
# - A MODULE is just a single .py file, e.g. `utils.py` -> `import utils`.
# - A PACKAGE is a folder containing an `__init__.py` file (can be empty),
#   which lets Python treat the folder as an importable namespace, e.g.:
#
#     myapp/
#       __init__.py
#       models.py
#       services/
#         __init__.py
#         email_service.py
#         sms_service.py
#
#   Then `import myapp.services.email_service` works, as does
#   `from myapp.services import email_service`.
# - A DISTRIBUTION (what you `pip install`) is a packaged-up project,
#   described by a `pyproject.toml` (modern) or `setup.py` (older), that
#   may contain one or more packages.


# ---------------------------------------------------------------------------
# 2. Absolute vs relative imports
# ---------------------------------------------------------------------------
# Given the structure above, INSIDE `services/sms_service.py` you could write:
#
#   Absolute import (preferred, unambiguous, works regardless of how the
#   file was run):
#       from myapp.services.email_service import send_email
#
#   Relative import (relative to the CURRENT package; only valid inside a
#   package, i.e. you can't run that file directly as a script):
#       from .email_service import send_email      # same folder
#       from ..models import User                  # one level up
#
# Rule of thumb: prefer absolute imports for clarity. Relative imports are
# handy inside a package to avoid repeating the full package name everywhere,
# but they only work when the file is imported as part of a package, not run
# directly with `python file.py`.


# ---------------------------------------------------------------------------
# 3. Why `__init__.py` matters
# ---------------------------------------------------------------------------
# - Its presence marks a folder as a regular package (required in older
#   Python; Python 3.3+ also supports "namespace packages" without it, but
#   an explicit __init__.py is still the common, recommended approach).
# - Code inside `__init__.py` runs once, the first time the package is
#   imported -- often used to expose a clean public API, e.g.:
#
#     # myapp/services/__init__.py
#     from .email_service import send_email
#     from .sms_service import send_sms
#
#   This lets callers write `from myapp.services import send_email` instead
#   of the longer `from myapp.services.email_service import send_email`.


# ---------------------------------------------------------------------------
# 4. Simulating a tiny package structure at runtime (for a self-contained demo)
# ---------------------------------------------------------------------------
# We build fake modules in memory with the `types` module just so this ONE
# file can demonstrate the import mechanics without needing real extra files
# on disk. In a real project you would simply create the .py files shown
# above instead of doing this.

def build_fake_package() -> None:
    myapp = types.ModuleType("myapp")
    myapp_services = types.ModuleType("myapp.services")

    email_service = types.ModuleType("myapp.services.email_service")
    email_service.send_email = lambda to: print(f"[email_service] sending email to {to}")

    sms_service = types.ModuleType("myapp.services.sms_service")
    sms_service.send_sms = lambda to: print(f"[sms_service] sending sms to {to}")

    myapp_services.email_service = email_service
    myapp_services.sms_service = sms_service
    myapp.services = myapp_services

    sys.modules["myapp"] = myapp
    sys.modules["myapp.services"] = myapp_services
    sys.modules["myapp.services.email_service"] = email_service
    sys.modules["myapp.services.sms_service"] = sms_service


def demo_imports() -> None:
    build_fake_package()

    # This is exactly the kind of absolute import you'd write in real code:
    from myapp.services.email_service import send_email
    from myapp.services.sms_service import send_sms

    send_email("alice@example.com")
    send_sms("+1-555-0100")


# ---------------------------------------------------------------------------
# 5. A recommended real-world layout for a small project
# ---------------------------------------------------------------------------
#   my_project/
#     pyproject.toml         <- project metadata, dependencies
#     README.md
#     src/
#       my_project/
#         __init__.py
#         main.py
#         models.py
#         services/
#           __init__.py
#           email_service.py
#     tests/
#       test_models.py
#       test_services.py


if __name__ == "__main__":
    demo_imports()
    print("\nSee the comments in this file for the actual package-structure rules --")
    print("the demo above only simulates imports so this stays a single runnable file.")
