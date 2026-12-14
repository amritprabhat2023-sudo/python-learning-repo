"""
CLI Chatbot using the Anthropic Claude API
--------------------------------------------
Setup:
  1. pip install anthropic
  2. Get an API key from https://console.anthropic.com/
  3. Set it as an environment variable (do NOT hardcode it in this file):
       Windows PowerShell:  $env:ANTHROPIC_API_KEY = "your-key-here"
       (persist across sessions with: setx ANTHROPIC_API_KEY "your-key-here")

This file reads the key from the environment and fails gracefully (with a
helpful message, not a crash) if the package or key is missing — so it's
still safe and educational to run even without an API key set up yet.
"""

import os
import sys


def get_api_key() -> str | None:
    return os.environ.get("ANTHROPIC_API_KEY")


def try_import_anthropic():
    try:
        import anthropic  # noqa: F401  (imported lazily to give a clean error if missing)
        return anthropic
    except ImportError:
        return None


def chat_once(client, model: str, history: list[dict]) -> str:
    """Send the full conversation history and get the assistant's reply."""
    response = client.messages.create(
        model=model,
        max_tokens=512,
        messages=history,
    )
    return response.content[0].text


def run_chat_loop():
    anthropic = try_import_anthropic()
    if anthropic is None:
        print("The 'anthropic' package is not installed.")
        print("Install it with:  pip install anthropic")
        return

    api_key = get_api_key()
    if not api_key:
        print("No ANTHROPIC_API_KEY environment variable found.")
        print("Set one first, e.g. in PowerShell:")
        print('  $env:ANTHROPIC_API_KEY = "your-key-here"')
        print("Get a key at: https://console.anthropic.com/")
        return

    client = anthropic.Anthropic(api_key=api_key)
    model = "claude-sonnet-5"  # a current Claude model id

    print("=== CLI Chatbot (Claude) ===  (type 'quit' to exit)\n")
    history: list[dict] = []

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == "quit":
            break
        if not user_input:
            continue

        history.append({"role": "user", "content": user_input})

        try:
            reply = chat_once(client, model, history)
        except Exception as e:
            # Covers auth errors, rate limits, network issues, etc. without crashing.
            print(f"API call failed: {e}")
            history.pop()  # remove the message that failed, so retrying is clean
            continue

        print(f"Claude: {reply}\n")
        history.append({"role": "assistant", "content": reply})

    print("Goodbye!")


def _explain_without_running():
    """Shown when we can't actually call the API — explains what WOULD happen,
    so the file is still educational without a key/package configured."""
    print("This script would normally:")
    print("  1. Read your message from the terminal")
    print("  2. Send the full conversation history to client.messages.create(...)")
    print("  3. Print Claude's reply and add it to the history")
    print("  4. Repeat until you type 'quit'")
    print("\nThe conversation `history` list is what gives the bot memory of earlier turns —")
    print("each entry is a dict like {'role': 'user'|'assistant', 'content': '...'}.")


if __name__ == "__main__":
    if try_import_anthropic() is None or not get_api_key():
        _explain_without_running()
        print("\n--- attempting run_chat_loop() anyway to show the real error handling ---\n")
    try:
        run_chat_loop()
    except (EOFError, KeyboardInterrupt):
        print("\nExited.")
        sys.exit(0)
