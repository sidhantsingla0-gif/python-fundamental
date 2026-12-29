import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def fetch_github_profile(username: str) -> dict | None:
    """Fetch public GitHub profile JSON using Python's built-in urllib."""
    url = f"https://api.github.com/users/{username}"
    req = Request(url, headers={"User-Agent": "python-fundamental-practice"})

    try:
        with urlopen(req, timeout=10) as response:
            status = response.status
            data = json.loads(response.read().decode("utf-8"))
            print(f"HTTP Status: {status}")
            return data
    except HTTPError as e:
        print(f"HTTP error {e.code}: {e.reason}")
    except URLError as e:
        print(f"Network error: {e.reason}")
    return None


profile = fetch_github_profile("sidhantsingla0-gif")
if profile:
    print("Username:", profile.get("login"))
    print("Public repos:", profile.get("public_repos"))
    print("Profile URL:", profile.get("html_url"))
