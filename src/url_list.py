"""Read manual article URLs from urls.txt."""

import os


URLS_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "urls.txt")


def read_manual_urls() -> list[str]:
    """Read URLs from urls.txt in the project root, one per line.

    Ignores blank lines and lines starting with # (comments).
    Returns an empty list if urls.txt does not exist.
    """
    if not os.path.exists(URLS_FILE):
        return []

    urls: list[str] = []
    with open(URLS_FILE, "r") as f:
        for line in f:
            stripped = line.strip()
            if stripped and not stripped.startswith("#"):
                urls.append(stripped)

    return urls
