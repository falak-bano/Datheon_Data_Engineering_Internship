"""
Task 1: Autonomous Web Scraper & Data Extractor
------------------------------------------------
Scrapes paginated book listings from https://books.toscrape.com
(a practice site built for scraping) and exports structured
CSV + JSON datasets into the ./data folder.
"""
import csv
import json
import logging
import time
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

# ---------------- Configuration ----------------
BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
HEADERS = {"User-Agent": "Mozilla/5.0 (Datheon Internship Scraper)"}
MAX_PAGES = 10          # 10 pages x 20 books = 200 records (set up to 50 for all 1000)
RETRIES = 3
DELAY_SECONDS = 1       # polite delay between requests
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(BASE_DIR / "scraper.log", encoding="utf-8"),
    ],
)


def fetch(url):
    """GET a page with retry + exception handling. Returns HTML or None."""
    for attempt in range(1, RETRIES + 1):
        try:
            resp = requests.get(url, headers=HEADERS, timeout=10)
            if resp.status_code == 404:
                return None  # no more pages
            resp.raise_for_status()
            resp.encoding = "utf-8"
            return resp.text
        except requests.RequestException as exc:
            logging.warning("Attempt %d failed for %s: %s", attempt, url, exc)
            time.sleep(2 * attempt)
    logging.error("Giving up on %s", url)
    return None


def parse_page(html, page_url):
    """Extract book records from one listing page."""
    soup = BeautifulSoup(html, "html.parser")
    records = []
    for card in soup.select("article.product_pod"):
        try:
            rating_word = card.select_one("p.star-rating")["class"][1]
            price_text = card.select_one("p.price_color").text
            price = float("".join(ch for ch in price_text if ch.isdigit() or ch == "."))
            records.append({
                "title": card.h3.a["title"],
                "price_gbp": price,
                "rating": RATING_MAP.get(rating_word),
                "availability": card.select_one("p.availability").text.strip(),
                "url": urljoin(page_url, card.h3.a["href"]),
            })
        except (AttributeError, TypeError, ValueError) as exc:
            logging.warning("Skipping a malformed item: %s", exc)
    return records


def save(records):
    """Export records to JSON and CSV."""
    with open(DATA_DIR / "books.json", "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
    with open(DATA_DIR / "books.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)


def main():
    all_records = []
    for page in range(1, MAX_PAGES + 1):
        url = BASE_URL.format(page)
        logging.info("Scraping page %d/%d", page, MAX_PAGES)
        html = fetch(url)
        if html is None:
            logging.info("No more pages or fetch failed. Stopping.")
            break
        all_records.extend(parse_page(html, url))
        time.sleep(DELAY_SECONDS)

    if not all_records:
        logging.error("No records scraped. Check your internet connection.")
        return

    save(all_records)
    logging.info("Done. %d records saved to %s", len(all_records), DATA_DIR)


if __name__ == "__main__":
    main()
