# crawl-openai-articles

Python crawler that discovers and downloads all articles from OpenAI's research index page and saves each as a clean Markdown file.

## Setup

1. Install Python dependencies:

```bash
pip install -r requirements.txt
```

2. Install Playwright browsers:

```bash
playwright install
```

## Usage

```bash
python -m src.main
```

Articles will be saved as Markdown files in the `output/` directory.
