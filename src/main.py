import argparse
from news_api import fetch_news
from utils import export_to_csv

def main():
    parser = argparse.ArgumentParser(description="News Aggregator CLI - Newsdata.io")
    parser.add_argument("--category", type=str, default="technology", help="Category (technology, business, sports, health)")
    parser.add_argument("--limit", type=int, default=5, help="Number of articles to fetch")
    parser.add_argument("--export", type=str, help="Export to CSV file")
    args = parser.parse_args()

    try:
        articles = fetch_news(category=args.category, limit=args.limit)
        for i, art in enumerate(articles, 1):
            print(f"{i}. {art['title']}\n   Source: {art['source']}\n   Author: {art['author']}\n   Published: {art['publishedAt']}\n   URL: {art['url']}\n   Description: {art['description']}\n")
        
        if args.export:
            export_to_csv(articles, filename=args.export)
    
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
