"""
Regular expressions (regex) let you search, match, and manipulate text
using patterns instead of manual character-by-character logic. The `re`
module is Python's built-in regex engine.
"""

import re


if __name__ == "__main__":
    text = "Contact us at support@example.com or sales@example.org, call 9876543210."

    # --- match() only checks the START of the string ---
    m = re.match(r"Contact", text)
    print(f"match() at start: {m.group() if m else None}")

    # --- search() finds the FIRST match ANYWHERE in the string ---
    s = re.search(r"\d{10}", text)  # \d = digit, {10} = exactly 10 of them
    print(f"search() phone number: {s.group() if s else None}")

    # --- findall() returns EVERY non-overlapping match as a list ---
    emails = re.findall(r"[\w.]+@[\w.]+", text)
    print(f"findall() emails: {emails}")

    # --- Groups: capture specific PARTS of a match with parentheses ---
    match = re.search(r"(\w+)@(\w+)\.(\w+)", text)
    if match:
        print(f"Full match: {match.group(0)}")
        print(f"  username: {match.group(1)}")
        print(f"  domain:   {match.group(2)}")
        print(f"  tld:      {match.group(3)}")

    # --- sub(): find and REPLACE ---
    masked = re.sub(r"\d{10}", "[PHONE REDACTED]", text)
    print(f"\nsub() masking phone numbers: {masked}")

    # --- Compiling a pattern once for reuse (slightly faster + cleaner) ---
    email_pattern = re.compile(r"[\w.]+@[\w.]+\.\w+")
    for candidate in ["a@b.com", "not-an-email", "x@y.org"]:
        is_valid = bool(email_pattern.fullmatch(candidate))
        print(f"  '{candidate}' looks like a valid email: {is_valid}")

    print("\nCommon pattern cheat-sheet:")
    print(r"  \d = digit        \w = word char     \s = whitespace")
    print(r"  +  = 1 or more    *  = 0 or more      ?  = 0 or 1")
    print(r"  ^  = start        $  = end            .  = any char")

    print("\nPitfall: forgetting the `r` prefix (raw string) means Python")
    print("tries to interpret backslashes itself (e.g. \\d becomes an escape")
    print("sequence attempt) before regex ever sees the pattern. ALWAYS use")
    print("r'pattern' for regex strings.")
