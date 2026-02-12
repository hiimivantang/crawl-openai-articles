"""Crawl and extract article content from OpenAI research URLs."""

from __future__ import annotations

from playwright.sync_api import sync_playwright, Browser


USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
)

# HTML elements to strip from the article content
STRIP_SELECTORS = [
    "nav",
    "header",
    "footer",
    "aside",
    "script",
    "style",
    "noscript",
    "iframe",
    "[role='navigation']",
    "[role='banner']",
    "[role='contentinfo']",
    "[aria-label='navigation']",
    ".nav",
    ".navbar",
    ".header",
    ".footer",
    ".sidebar",
    ".menu",
    ".cookie-banner",
    ".social-share",
]


def extract_article(url: str, browser: Browser | None = None) -> dict[str, str] | None:
    """Extract the main article content from a given URL.

    Args:
        url: The article URL to crawl.
        browser: Optional Playwright browser instance for reuse.

    Returns:
        A dict with 'title' and 'html_content' keys, or None if extraction fails.
    """
    owns_browser = browser is None

    try:
        pw = None
        if owns_browser:
            pw = sync_playwright().start()
            browser = pw.chromium.launch(headless=True)

        assert browser is not None
        page = browser.new_page(user_agent=USER_AGENT)
        page.goto(url, wait_until="networkidle", timeout=30000)

        # Extract the page title
        title = page.title() or ""
        # Clean up common title suffixes
        for suffix in [" | OpenAI", " - OpenAI", " — OpenAI"]:
            if title.endswith(suffix):
                title = title[: -len(suffix)]
        title = title.strip()

        if not title:
            # Try to get title from the first h1
            h1 = page.query_selector("h1")
            if h1:
                title = (h1.inner_text() or "").strip()

        # Strip non-content elements from the page
        for selector in STRIP_SELECTORS:
            page.evaluate(
                """(sel) => {
                    document.querySelectorAll(sel).forEach(el => el.remove());
                }""",
                selector,
            )

        # Try to find the main article content area
        content_el = None
        content_selectors = [
            "article",
            "main",
            "[role='main']",
            ".article-content",
            ".post-content",
            ".entry-content",
            "#content",
        ]
        for sel in content_selectors:
            content_el = page.query_selector(sel)
            if content_el:
                break

        if content_el:
            html_content: str = content_el.inner_html()
        else:
            # Fallback: use body content
            body = page.query_selector("body")
            html_content = body.inner_html() if body else ""

        page.close()

        if owns_browser:
            browser.close()
            if pw:
                pw.stop()

        if not html_content.strip():
            return None

        return {"title": title, "html_content": html_content}

    except Exception as e:
        print(f"  Error extracting {url}: {e}")
        return None
