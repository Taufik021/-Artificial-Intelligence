import feedparser

url = "https://news.republika.co.id/rss"

feed = feedparser.parse(url)

print("Status RSS:", feed.get("status"))
print("Jumlah artikel:", len(feed.entries))

for artikel in feed.entries[:10]:
    print("\nJudul:", artikel.get("title"))
    print("Link:", artikel.get("link"))