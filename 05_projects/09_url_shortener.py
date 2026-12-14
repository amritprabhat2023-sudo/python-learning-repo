"""
URL Shortener (In-Memory Simulation)
-------------------------------------
Demonstrates the core logic behind a URL shortener (like bit.ly) WITHOUT
needing a real server or database: a dict mapping short_code -> long_url,
plus a random code generator. This is exactly the data-structure logic a
real backend would use, just without the HTTP layer.
"""

import secrets
import string


class URLShortener:
    def __init__(self, code_length: int = 6):
        self.code_length = code_length
        self._store: dict[str, str] = {}       # short_code -> long_url
        self._reverse: dict[str, str] = {}      # long_url -> short_code (avoid duplicate codes for same URL)

    def _generate_code(self) -> str:
        alphabet = string.ascii_letters + string.digits
        while True:
            code = "".join(secrets.choice(alphabet) for _ in range(self.code_length))
            if code not in self._store:  # ensure uniqueness
                return code

    def shorten(self, long_url: str) -> str:
        if long_url in self._reverse:
            return self._reverse[long_url]  # already shortened before, reuse it

        code = self._generate_code()
        self._store[code] = long_url
        self._reverse[long_url] = code
        return code

    def expand(self, short_code: str) -> str | None:
        return self._store.get(short_code)

    def stats(self) -> dict:
        return {"total_urls": len(self._store)}


if __name__ == "__main__":
    shortener = URLShortener()

    urls_to_shorten = [
        "https://www.python.org/downloads/",
        "https://docs.python.org/3/library/secrets.html",
        "https://www.python.org/downloads/",  # duplicate on purpose
    ]

    codes = []
    for url in urls_to_shorten:
        code = shortener.shorten(url)
        codes.append(code)
        print(f"Shortened: {url}\n  -> short code: {code}\n")

    print("Notice the duplicate URL reused the same code:", codes[0] == codes[2])

    print("\nExpanding codes back to original URLs:")
    for code in codes:
        print(f"  {code} -> {shortener.expand(code)}")

    print("\nTrying to expand a code that doesn't exist:")
    print(" ", shortener.expand("doesnotexist"))

    print("\nStats:", shortener.stats())
