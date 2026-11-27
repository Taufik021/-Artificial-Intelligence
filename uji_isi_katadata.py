
import requests
import feedparser
from bs4 import BeautifulSoup

url = "https://katadata.co.id/rss"

headers = {
    "User-Agent": "Mozilla/5.0"
}

# Mengambil RSS
response = requests.get(url, headers=headers, timeout=20)
feed = feedparser.parse(response.content)

# Mengambil artikel pertama
artikel = feed.entries[0]
link = artikel.get("link", "")

print("Link artikel:", link)

# Mengakses halaman artikel
response = requests.get(link, headers=headers, timeout=20)

print("Status halaman:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

# Mengambil judul
judul = soup.find("h1")

if judul:
    print("\nJudul:", judul.get_text(strip=True))

# Mengambil isi paragraf
paragraf = soup.find_all("p")

isi = "\n".join(
    p.get_text(" ", strip=True)
    for p in paragraf
    if len(p.get_text(strip=True)) > 40
)

print("\nIsi Berita:\n")
print(isi)

print("\nJumlah karakter isi berita:", len(isi))

