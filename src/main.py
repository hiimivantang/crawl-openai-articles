"""Main entry point for the OpenAI articles crawler."""

import time

from playwright.sync_api import sync_playwright

from src.converter import save_as_markdown
from src.discovery import discover_urls
from src.extractor import extract_article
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
    total = len(all_urls)
    print(f"Total unique URLs to crawl: {total}")

    if not all_urls:
        print("No URLs to crawl. Exiting.")
        return

    # Crawl each article with a shared browser instance
    success_count = 0
    fail_count = 0

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)

        for i, url in enumerate(all_urls, start=1):
            try:
                print(f"\nCrawling {i}/{total}: {url}")
                article = extract_article(url, browser=browser)

                if article is None:
                    print(f"  Failed to extract content from {url}")
                    fail_count += 1
                else:
                    title = article["title"]
                    print(f"  Extracted: {title}")
                    saved = save_as_markdown(title, article["html_content"])
                    if saved:
                        success_count += 1
                    else:
                        fail_count += 1

            except Exception as e:
                print(f"  Error processing {url}: {e}")
                fail_count += 1

            # Rate limit: wait between requests
            if i < total:
                time.sleep(1.5)

        browser.close()

    # Print final summary
    print("\n=======================")
    print("Crawl Complete!")
    print(f"  Total URLs discovered: {total}")
    print(f"  Successfully saved:    {success_count}")
    print(f"  Failed/skipped:        {fail_count}")


if __name__ == "__main__":
    main()
