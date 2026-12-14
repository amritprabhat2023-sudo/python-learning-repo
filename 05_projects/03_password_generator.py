"""
Password Generator
-------------------
Generates a random, configurable password using the `secrets` module
(NOT `random` — `secrets` is cryptographically secure and is the correct
choice whenever you're generating anything security-related).
"""

import secrets
import string


def generate_password(
    length: int = 12,
    use_uppercase: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
) -> str:
    if length < 4:
        raise ValueError("Password length should be at least 4 for reasonable strength")

    pool = list(string.ascii_lowercase)
    required_chars = []  # guarantee at least one of each requested character class

    if use_uppercase:
        pool += list(string.ascii_uppercase)
        required_chars.append(secrets.choice(string.ascii_uppercase))
    if use_digits:
        pool += list(string.digits)
        required_chars.append(secrets.choice(string.digits))
    if use_symbols:
        symbols = "!@#$%^&*()-_=+"
        pool += list(symbols)
        required_chars.append(secrets.choice(symbols))

    remaining_length = length - len(required_chars)
    random_part = [secrets.choice(pool) for _ in range(remaining_length)]

    password_chars = required_chars + random_part
    # Shuffle so the guaranteed chars aren't always at the front (secrets.SystemRandom
    # gives us a secure shuffle, unlike random.shuffle)
    secrets.SystemRandom().shuffle(password_chars)

    return "".join(password_chars)


def estimate_strength(password: str) -> str:
    """A rough, simplified strength estimate for demo purposes."""
    classes_used = sum([
        any(c.islower() for c in password),
        any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() for c in password),
    ])
    if len(password) >= 12 and classes_used >= 3:
        return "Strong"
    elif len(password) >= 8 and classes_used >= 2:
        return "Medium"
    return "Weak"


if __name__ == "__main__":
    print("=== Password Generator Demo ===\n")

    configs = [
        {"length": 8, "use_uppercase": False, "use_digits": True, "use_symbols": False},
        {"length": 12, "use_uppercase": True, "use_digits": True, "use_symbols": False},
        {"length": 16, "use_uppercase": True, "use_digits": True, "use_symbols": True},
    ]

    for cfg in configs:
        pw = generate_password(**cfg)
        print(f"Config {cfg}")
        print(f"  -> Password: {pw}   (Strength: {estimate_strength(pw)})\n")

    # Generate a few passwords with the default config to show randomness
    print("Five default (length=12) passwords:")
    for _ in range(5):
        print(" ", generate_password())
