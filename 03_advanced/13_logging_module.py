"""
The `logging` module: why real applications use it instead of print(),
log levels, handlers, and formatting.
"""

import logging
import sys


# ---------------------------------------------------------------------------
# 1. Why not just use print()?
# ---------------------------------------------------------------------------
# print() has no concept of severity, no timestamps, can't be redirected to
# a file and the console at once, and can't be turned off selectively in
# production. logging solves all of this:
#   - Levels let you filter (show only warnings+ in prod, everything in dev)
#   - Handlers let you send output to multiple places (console, file, network)
#   - Formatters let you control exactly what each log line looks like
#   - It's the standard other libraries you import also use


# ---------------------------------------------------------------------------
# 2. Log levels, from least to most severe
# ---------------------------------------------------------------------------
# DEBUG    - detailed diagnostic info, useful only when debugging
# INFO     - confirmation that things are working as expected
# WARNING  - something unexpected happened, but the app still works
# ERROR    - a real problem, some functionality failed
# CRITICAL - a serious error, the program may not be able to continue

def demo_levels() -> None:
    logger = logging.getLogger("demo_levels")
    logger.setLevel(logging.DEBUG)

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter("%(levelname)-8s %(name)s: %(message)s"))
    logger.addHandler(handler)
    logger.propagate = False  # avoid double-printing via the root logger

    logger.debug("Connecting to database...")
    logger.info("User 'alice' logged in")
    logger.warning("API response took longer than expected (2.3s)")
    logger.error("Failed to process payment for order #123")
    logger.critical("Database connection pool exhausted!")


# ---------------------------------------------------------------------------
# 3. Setting the level filters what gets shown
# ---------------------------------------------------------------------------
# If you set the logger's level to WARNING, DEBUG and INFO messages are
# silently dropped -- this is how you turn down verbosity in production
# without deleting any log statements from the code.

def demo_level_filtering() -> None:
    logger = logging.getLogger("demo_filtering")
    logger.setLevel(logging.WARNING)  # only WARNING and above will show

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter("%(levelname)-8s %(message)s"))
    logger.addHandler(handler)
    logger.propagate = False

    logger.debug("This will NOT be shown")
    logger.info("This will NOT be shown either")
    logger.warning("This WILL be shown")
    logger.error("This WILL be shown")


# ---------------------------------------------------------------------------
# 4. Logging to a file
# ---------------------------------------------------------------------------

def demo_file_logging(log_path: str) -> None:
    logger = logging.getLogger("demo_file_logging")
    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler(log_path, mode="w")
    file_handler.setFormatter(
        logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
    )
    logger.addHandler(file_handler)
    logger.propagate = False

    logger.info("Application started")
    logger.warning("Low disk space")
    logger.info("Application finished")

    file_handler.close()
    logger.removeHandler(file_handler)

    with open(log_path, "r") as f:
        print(f"--- contents of {log_path} ---")
        print(f.read().rstrip())


# ---------------------------------------------------------------------------
# 5. Logging exceptions with full tracebacks
# ---------------------------------------------------------------------------

def demo_exception_logging() -> None:
    logger = logging.getLogger("demo_exceptions")
    logger.setLevel(logging.ERROR)
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
    logger.addHandler(handler)
    logger.propagate = False

    try:
        1 / 0
    except ZeroDivisionError:
        # logger.exception() automatically includes the traceback -- use it
        # inside an `except` block instead of logger.error() when you want
        # the full stack trace recorded.
        logger.exception("Division failed")


if __name__ == "__main__":
    print("=== Levels demo ===")
    demo_levels()

    print("\n=== Level filtering demo (only WARNING+ shown) ===")
    demo_level_filtering()

    print("\n=== File logging demo ===")
    demo_file_logging("demo_app.log")

    print("\n=== Exception logging demo ===")
    demo_exception_logging()

    import os
    os.remove("demo_app.log")  # cleanup the file created by this demo
