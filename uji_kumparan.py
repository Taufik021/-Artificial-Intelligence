import feedparser

url = "https://lapi.kumparan.com/v2.0/rss/"

feed = feedparser.parse(url)

print("Status RSS:", feed.get("status"))
print("Jumlah artikel ditemukan:", len(feed.entries))

print("\n10 Artikel Pertama:\n")

for artikel in feed.entries[:10]:
    print("Judul:", artikel.get("title"))
    print("Link:", artikel.get("link"))
    print("-" * 60)