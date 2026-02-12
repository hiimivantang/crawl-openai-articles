"""Discover article URLs from OpenAI's research index page."""

import time
from playwright.sync_api import sync_playwright


RESEARCH_INDEX_URL = "https://openai.com/research/index/"


def discover_urls() -> list[str]:
    """Discover all article URLs from OpenAI's research index page.

    Uses Playwright to load the page, scrolls to load all articles,
    and extracts deduplicated absolute URLs pointing to /research/* paths.
    """
    urls: list[str] = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(RESEARCH_INDEX_URL, wait_until="networkidle")

        # Scroll to load all articles (handle infinite scroll / load-more)
        previous_height = 0
        max_scrolls = 100
        for _ in range(max_scrolls):
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            time.sleep(1.5)
            current_height = page.evaluate("document.body.scrollHeight")
            if current_height == previous_height:
                break
            previous_height = current_height

        # Extract all links pointing to /research/* paths
        links = page.query_selector_all("a[href]")
        for link in links:
            href = link.get_attribute("href")
            if href is None:
                continue
            # Normalize relative URLs to absolute
            if href.startswith("/research/") and href != "/research/" and href != "/research/index/":
                absolute_url = f"https://openai.com{href}"
                urls.append(absolute_url)
            elif href.startswith("https://openai.com/research/") and href != "https://openai.com/research/" and href != "https://openai.com/research/index/":
                urls.append(href)

        browser.close()

    # Deduplicate while preserving order
    seen: set[str] = set()
    deduplicated: list[str] = []
    for url in urls:
        # Strip trailing slash for dedup consistency
        normalized = url.rstrip("/")
        if normalized not in seen:
            seen.add(normalized)
            deduplicated.append(url)

    print(f"Discovered {len(deduplicated)} article URLs from {RESEARCH_INDEX_URL}")
    return deduplicated
