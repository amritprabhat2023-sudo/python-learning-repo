"""
Beyond basic try/except: catching multiple exception types, exception
chaining with `raise ... from ...`, the else clause, and finally's
subtle interaction with return statements.
"""


def parse_and_divide(a_str, b_str):
    try:
        a = int(a_str)
        b = int(b_str)
        result = a / b
    except ValueError as e:
        print(f"Conversion error: {e}")
        raise
    except ZeroDivisionError as e:
        print(f"Division error: {e}")
        raise
    else:
        # `else` runs ONLY if the try block succeeded with no exception --
        # keeps "success path" code visually separate from error handling.
        print(f"Success: {a} / {b} = {result}")
        return result
    finally:
        # `finally` ALWAYS runs -- exception or not, even if we returned above.
        print("(cleanup: parse_and_divide finished attempting)")


def load_config(path):
    try:
        with open(path) as f:
            return f.read()
    except FileNotFoundError as e:
        # Exception chaining: `raise ... from e` preserves the ORIGINAL
        # traceback as `__cause__`, so debugging shows the real root cause
        # instead of just "some RuntimeError happened out of nowhere".
        raise RuntimeError(f"Could not load config from {path}") from e


def finally_vs_return_pitfall():
    def risky():
        try:
            return "from try"
        finally:
            print("finally still runs even though try already returned")
    return risky()


if __name__ == "__main__":
    print("Multiple except blocks + else + finally:")
    try:
        parse_and_divide("10", "2")
    except (ValueError, ZeroDivisionError):
        pass

    print()
    try:
        parse_and_divide("10", "0")
    except ZeroDivisionError:
        print("(caught again at the call site after re-raise)")

    print("\nException chaining demo:")
    try:
        load_config("this_file_does_not_exist.cfg")
    except RuntimeError as e:
        print(f"Caught: {e}")
        print(f"Original cause preserved: {e.__cause__!r}")

    print("\nfinally-vs-return pitfall:")
    print("Return value:", finally_vs_return_pitfall())

    print("\nBig pitfall: never use a bare `except:` -- it catches EVERYTHING,")
    print("including KeyboardInterrupt and SystemExit, hiding real bugs.")
    print("Always catch specific exception types.")
