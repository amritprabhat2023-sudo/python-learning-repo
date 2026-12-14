"""
Building command-line tools with `argparse`: positional args, optional
flags, types, defaults, and help text.

Try running this file with different arguments from the terminal, e.g.:
    python 14_argparse_cli_apps.py Alice
    python 14_argparse_cli_apps.py Alice --greeting Hi --times 3
    python 14_argparse_cli_apps.py Alice --shout
    python 14_argparse_cli_apps.py --help
"""

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="A tiny CLI tool that greets someone, to demonstrate argparse."
    )

    # ---------------------------------------------------------------------
    # Positional argument -- required, order matters, no leading --
    # ---------------------------------------------------------------------
    parser.add_argument(
        "name",
        type=str,
        help="Name of the person to greet (required, positional)",
    )

    # ---------------------------------------------------------------------
    # Optional arguments -- start with -- (or a short -x form), any order
    # ---------------------------------------------------------------------
    parser.add_argument(
        "--greeting",
        "-g",
        type=str,
        default="Hello",
        help="Greeting word to use (default: 'Hello')",
    )

    parser.add_argument(
        "--times",
        "-t",
        type=int,
        default=1,
        help="How many times to repeat the greeting (default: 1)",
    )

    # A flag with no value -- its presence sets True, absence leaves False.
    parser.add_argument(
        "--shout",
        action="store_true",
        help="If set, print the greeting in UPPERCASE",
    )

    # An argument restricted to a fixed set of choices.
    parser.add_argument(
        "--language",
        choices=["en", "fr", "es"],
        default="en",
        help="Language of the greeting (default: en)",
    )

    return parser


TRANSLATIONS = {
    "en": "Hello",
    "fr": "Bonjour",
    "es": "Hola",
}


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()  # reads sys.argv automatically

    greeting = args.greeting if args.greeting != "Hello" else TRANSLATIONS[args.language]
    message = f"{greeting}, {args.name}!"

    if args.shout:
        message = message.upper()

    for _ in range(args.times):
        print(message)


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# Notes:
# - `-h`/`--help` is added automatically by argparse -- try it.
# - If required arguments are missing or a value fails to convert to `type`,
#   argparse prints a usage message and exits -- you don't have to handle
#   that yourself.
# - For more complex CLIs (multiple subcommands like `git commit`, `git push`),
#   look into `parser.add_subparsers()`.
# ---------------------------------------------------------------------------
