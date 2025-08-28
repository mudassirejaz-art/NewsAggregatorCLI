import requests

API_KEY = "pub_50c986006e2745418c7720cfaf357553"
BASE_URL = "https://newsdata.io/api/1/news"

VALID_CATEGORIES = ["technology", "business", "sports", "health", "science", "entertainment"]
VALID_COUNTRIES = ["us", "in", "gb", "ca"]

def fetch_news(category="technology", limit=5, country="us"):
    if category not in VALID_CATEGORIES:
        category = "technology"
    if country not in VALID_COUNTRIES:
        country = "us"
    
    params = {
        "apikey": API_KEY,
        "category": category,
        "country": country,
        "language": "en",
        "page": None  # Remove page for free plan
    }
    
    response = requests.get(BASE_URL, params={k: v for k, v in params.items() if v is not None})
    if response.status_code != 200:
        raise Exception(f"Error fetching news: {response.text}")
    
    data = response.json()
    articles = data.get("results", [])[:limit]
    news_list = []
    for art in articles:
        news_list.append({
            "title": art.get("title"),
            "description": art.get("description"),
            "url": art.get("link"),
            "source": art.get("source_id"),
            "author": art.get("creator")[0] if art.get("creator") else "N/A",
            "publishedAt": art.get("pubDate"),
            "content": art.get("content") or "N/A"
        })
    return news_list
