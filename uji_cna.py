import requests
import feedparser

url = "https://www.cna.id/api/v1/rss-outbound-feed?_format=xml"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(
    url,
    headers=headers,
    timeout=20
)

print("Status:", response.status_code)

feed = feedparser.parse(response.content)

print("Jumlah artikel ditemukan:", len(feed.entries))

print("\n10 Artikel Pertama:\n")

for artikel in feed.entries[:10]:
    print("Judul:", artikel.get("title", ""))
    print("Link:", artikel.get("link", ""))
    print("-" * 50)