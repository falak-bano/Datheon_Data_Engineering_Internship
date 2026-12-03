# Datheon Data Engineering Internship

Python for Data Engineering & Automation Internship (Datheon, 4 weeks).

This repository contains my completed tasks for the internship.

## Completed Tasks

| Task | Title | Status |
|------|-------|--------|
| 1 | Autonomous Web Scraper & Data Extractor | Done |
| 2 | Automated Data Cleaning & Schema Transformation | Planned |

---

## Task 1: Autonomous Web Scraper & Data Extractor

A Python scraper that navigates a paginated website, parses HTML with
BeautifulSoup4, and exports structured records to CSV and JSON.

**Target site:** [books.toscrape.com](https://books.toscrape.com) (a public practice site made for scraping)

### Features
- Pagination loop across multiple listing pages
- Custom `User-Agent` header
- Retry logic with backoff and exception handling
- Skips malformed items instead of crashing
- Polite delay between requests
- Logging to console and `scraper.log`
- Exports `books.csv` and `books.json`

### Extracted Fields
| Field | Description |
|-------|-------------|
| title | Book title |
| price_gbp | Price in GBP (float) |
| rating | Star rating (1 to 5) |
| availability | Stock status |
| url | Link to the book page |

### Architecture

```
requests (fetch + retry)
      |
      v
BeautifulSoup (parse HTML cards)
      |
      v
Python dicts (clean types)
      |
      v
CSV + JSON export  ->  task1_web_scraper/data/
```

### Project Structure

```
Datheon_Data_Engineering_Internship/
|-- README.md
|-- .gitignore
`-- task1_web_scraper/
    |-- scraper.py
    |-- requirements.txt
    `-- data/
        |-- books.csv
        `-- books.json
```

### Installation

```bash
git clone https://github.com/<your-username>/Datheon_Data_Engineering_Internship.git
cd Datheon_Data_Engineering_Internship/task1_web_scraper

python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

### Usage

```bash
python scraper.py
```

Output files are written to `task1_web_scraper/data/`.
To scrape all 1000 books, change `MAX_PAGES = 50` in `scraper.py`.

### Sample Output (CSV)

```
title,price_gbp,rating,availability,url
A Light in the Attic,51.77,3,In stock,https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html
```

### Tech Stack
Python 3, requests, BeautifulSoup4

---

## Author
**<Falak bano>** | Datheon Internship Participant
LinkedIn: http//www.linkedin.com/in/falak-bano
