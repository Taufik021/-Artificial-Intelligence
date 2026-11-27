
import requests
from bs4 import BeautifulSoup

url_rss = "https://www.republika.co.id/rss"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(
    url_rss,
    headers=headers,
    timeout=20
)

response.raise_for_status()

soup = BeautifulSoup(response.content, "xml")

items = soup.find_all("item")

print("Jumlah artikel ditemukan:", len(items))

print("\n10 Artikel Pertama:")

for item in items[:10]:
    judul = item.title.get_text(strip=True) if item.title else ""
    link = item.link.get_text(strip=True) if item.link else ""

    print("\nJudul:", judul)
    print("Link:", link)
