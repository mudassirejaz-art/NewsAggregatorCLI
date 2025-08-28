import csv

def export_to_csv(articles, filename="news.csv"):
    keys = ["title", "description", "url", "source", "author", "publishedAt", "content"]
    with open(filename, "w", newline="", encoding="utf-8") as f:
        dict_writer = csv.DictWriter(f, fieldnames=keys)
        dict_writer.writeheader()
        dict_writer.writerows(articles)
    print(f"News exported to {filename}")
