"""
Basic Web Scraper
------------------
Setup: pip install requests

Fetches a stable public page (https://example.com, a page maintained by IANA
specifically for use in examples/documentation) and extracts basic info with
simple string/regex parsing — no HTML-parsing library required, to keep this
dependency-light. (For serious scraping, use `pip install beautifulsoup4`.)

Wrapped in try/except so it fails gracefully if you have no internet access.
"""

import re
import requests

URL = "https://example.com"


def fetch_page(url: str) -> str | None:
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()  # raises if status is 4xx/5xx
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Could not fetch {url}: {e}")
        return None


def extract_title(html: str) -> str | None:
    match = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
    return match.group(1).strip() if match else None


def extract_paragraphs(html: str) -> list[str]:
    # A naive regex-based extraction — good enough for a simple demo page.
    matches = re.findall(r"<p>(.*?)</p>", html, re.IGNORECASE | re.DOTALL)
    return [re.sub(r"<.*?>", "", m).strip() for m in matches]  # strip nested tags


def extract_links(html: str) -> list[str]:
    return re.findall(r'href=["\'](.*?)["\']', html, re.IGNORECASE)


def offline_fallback_demo():
    """Runs the exact same parsing logic against a hardcoded HTML string,
    so the file still demonstrates real output with zero internet access."""
    sample_html = """
    <html><head><title>Example Domain</title></head>
    <body>
      <h1>Example Domain</h1>
      <p>This domain is for use in illustrative examples in documents.</p>
      <p><a href="https://www.iana.org/domains/example">More information...</a></p>
    </body></html>
    """
    print("Title:", extract_title(sample_html))
    print("Paragraphs:", extract_paragraphs(sample_html))
    print("Links:", extract_links(sample_html))


if __name__ == "__main__":
    print(f"=== Attempting to scrape {URL} ===")
    html = fetch_page(URL)

    if html:
        print("Title:", extract_title(html))
        print("Paragraphs:", extract_paragraphs(html))
        print("Links found:", extract_links(html))
    else:
        print("\nFalling back to an offline demo with hardcoded HTML:")
        offline_fallback_demo()
