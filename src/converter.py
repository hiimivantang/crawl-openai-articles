"""Convert extracted HTML to Markdown and save to files."""

from __future__ import annotations

import os

from markdownify import markdownify as md  # type: ignore[import-untyped]
from slugify import slugify  # type: ignore[import-untyped]


def save_as_markdown(
    title: str, html_content: str | None, output_dir: str = "output"
) -> bool:
    """Convert HTML content to Markdown and save as a file.

    Args:
        title: The article title, used to generate the filename.
        html_content: The HTML content to convert.
        output_dir: Directory to save Markdown files in.

    Returns:
        True if the file was saved successfully, False otherwise.
    """
    if not html_content:
        return False

    # Generate slugified filename
    filename = slugify(title) + ".md" if title else "untitled.md"
    filepath = os.path.join(output_dir, filename)

    # Skip if file already exists
    if os.path.exists(filepath):
        print(f"  Skipping (already exists): {filename}")
        return False

    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)

    # Convert HTML to Markdown
    markdown_content = md(
        html_content,
        heading_style="ATX",
        code_language="",
        strip=["img"],
    )

    # Prepend title as H1
    full_content = f"# {title}\n\n{markdown_content}" if title else markdown_content

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(full_content)

    print(f"  Saved: {filename}")
    return True
