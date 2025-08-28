# News Aggregator CLI 📰

A **production-ready CLI tool** to fetch top news articles by category using Newsdata.io API and optionally export them to CSV.

---

## Features ✅

* Fetch top news by category: technology, business, sports, health, science, entertainment
* Limit number of articles
* Export news to CSV
* Clean console output
* Handles missing data with 'N/A'
* Professional CLI with arguments for flexibility

---

## Setup ⚡

1. Clone the repo:

```bash
git clone https://github.com/mudassirejaz-art/NewsAggregatorCLI
cd NewsAggregatorCLI
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create `.env` file and add your Newsdata.io API key:

```
API_KEY=your_newsdata_api_key_here
```

---

## Usage 💻

Basic fetch (console output only):

```bash
python src/main.py --category technology --limit 5
```

Fetch and export to CSV:

```bash
python src/main.py --category technology --limit 5 --export tech_news.csv
```

Arguments:

* `--category`: news category (default: technology)
* `--limit`: number of articles (default: 5)
* `--export`: filename to export CSV (optional)

---

## Example Output

```
1. Apple releases new product line
   Source: techcrunch
   Author: John Doe
   Published: 2025-08-27 09:30:00
   URL: https://techcrunch.com/...
   Description: Apple launches latest devices...
```

---

## Notes 📝

* Free Newsdata.io API has limits: 100 requests/day
* Some articles may have missing fields, handled as 'N/A'
* Ensure `.env` file is present before running the CLI

---

## License

MIT License
