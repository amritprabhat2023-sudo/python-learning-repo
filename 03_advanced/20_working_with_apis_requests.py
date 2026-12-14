"""
Working with web APIs using the `requests` library: GET/POST, headers,
query params, and error handling.

Setup:
    pip install requests

This demo calls a free public test API (https://jsonplaceholder.typicode.com)
which is safe to hit without any API key. Every network call below is
wrapped in try/except so this file still runs (and tells you what happened)
even without an internet connection.
"""

try:
    import requests
except ImportError:
    requests = None  # handled gracefully in main()


# ---------------------------------------------------------------------------
# 1. A basic GET request
# ---------------------------------------------------------------------------

def demo_get() -> None:
    url = "https://jsonplaceholder.typicode.com/posts/1"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()  # raises requests.HTTPError for 4xx/5xx status codes
        data = response.json()       # parses the JSON response body into a dict
        print(f"GET {url}")
        print(f"  status: {response.status_code}")
        print(f"  title:  {data['title']}")
    except requests.exceptions.RequestException as e:
        print(f"GET request failed (this is fine without internet): {e}")


# ---------------------------------------------------------------------------
# 2. GET with query parameters
# ---------------------------------------------------------------------------
# Passing `params=` lets requests build the query string safely
# (e.g. spaces and special characters get URL-encoded automatically).

def demo_get_with_params() -> None:
    url = "https://jsonplaceholder.typicode.com/comments"
    try:
        response = requests.get(url, params={"postId": 1}, timeout=5)
        response.raise_for_status()
        comments = response.json()
        print(f"GET {response.url}")
        print(f"  got {len(comments)} comments for postId=1")
    except requests.exceptions.RequestException as e:
        print(f"GET with params failed (this is fine without internet): {e}")


# ---------------------------------------------------------------------------
# 3. POST with a JSON body and custom headers
# ---------------------------------------------------------------------------

def demo_post() -> None:
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {"title": "My Post", "body": "Learning requests", "userId": 1}
    headers = {"Content-Type": "application/json"}

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=5)
        response.raise_for_status()
        created = response.json()
        print(f"POST {url}")
        print(f"  status: {response.status_code}")
        print(f"  created (fake) resource: {created}")
    except requests.exceptions.RequestException as e:
        print(f"POST request failed (this is fine without internet): {e}")


# ---------------------------------------------------------------------------
# 4. Handling different kinds of failures explicitly
# ---------------------------------------------------------------------------
# requests raises specific exception subtypes so you can react differently:
#   - requests.exceptions.ConnectionError  -> couldn't reach the server at all
#   - requests.exceptions.Timeout          -> server took too long to respond
#   - requests.exceptions.HTTPError        -> got a response, but 4xx/5xx status
#   - requests.exceptions.RequestException -> base class catching all of the above

def demo_error_handling() -> None:
    # A deliberately bad URL to demonstrate ConnectionError handling.
    url = "https://this-domain-does-not-exist-12345.example"
    try:
        requests.get(url, timeout=3)
    except requests.exceptions.ConnectionError:
        print(f"Correctly caught: could not connect to {url}")
    except requests.exceptions.Timeout:
        print(f"Correctly caught: request to {url} timed out")
    except requests.exceptions.RequestException as e:
        print(f"Correctly caught some other request error: {e}")

    # A URL that returns a real 404 status.
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/posts/999999", timeout=5)
        response.raise_for_status()
    except requests.exceptions.HTTPError as e:
        print(f"Correctly caught HTTP error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Network unavailable, skipped 404 demo: {e}")


if __name__ == "__main__":
    if requests is None:
        print("The 'requests' library isn't installed. Run: pip install requests")
    else:
        demo_get()
        print()
        demo_get_with_params()
        print()
        demo_post()
        print()
        demo_error_handling()
