"""Main entry point for the OpenAI articles crawler."""

from src.discovery import discover_urls
from src.url_list import read_manual_urls


def merge_urls(discovered: list[str], manual: list[str]) -> list[str]:
    """Merge discovered and manual URLs, deduplicating by normalized form."""
    seen: set[str] = set()
    merged: list[str] = []
    for url in discovered + manual:
        normalized = url.rstrip("/")
        if normalized not in seen:
            seen.add(normalized)
            merged.append(url)
    return merged


def main() -> None:
    """Run the crawler pipeline."""
    print("OpenAI Articles Crawler")
    print("=======================")

    # Discover URLs from research index page
    discovered = discover_urls()

    # Read manual URLs from urls.txt
    manual = read_manual_urls()
    if manual:
        print(f"Read {len(manual)} manual URL(s) from urls.txt")

    # Merge and deduplicate
    all_urls = merge_urls(discovered, manual)
    print(f"Total unique URLs to crawl: {len(all_urls)}")


if __name__ == "__main__":
    main()
