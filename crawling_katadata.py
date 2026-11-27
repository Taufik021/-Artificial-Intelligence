
import requests
import feedparser
import csv
import time
from bs4 import BeautifulSoup

url = "https://katadata.co.id/rss"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers, timeout=20)
feed = feedparser.parse(response.content)

data_berita = []

for artikel in feed.entries:
    judul = artikel.get("title", "")
    link = artikel.get("link", "")

    try:
        halaman = requests.get(
            link,
            headers=headers,
            timeout=20
        )

        halaman.raise_for_status()

        soup = BeautifulSoup(halaman.text, "html.parser")

        paragraf = soup.find_all("p")

        isi = "\n".join(
            p.get_text(" ", strip=True)
            for p in paragraf
            if len(p.get_text(strip=True)) > 40
        )

        if len(isi) > 200:
            data_berita.append({
                "sumber": "Katadata",
                "judul": judul,
                "isi": isi,
                "link": link
            })

            print("Berhasil:", judul)

        else:
            print("Isi kosong:", judul)

    except Exception as e:
        print("Gagal:", judul, e)

    time.sleep(1)

# Simpan ke CSV
with open(
    "dataset_katadata.csv",
    "w",
    newline="",
    encoding="utf-8-sig"
) as file:

    kolom = ["sumber", "judul", "isi", "link"]

    writer = csv.DictWriter(file, fieldnames=kolom)
    writer.writeheader()
    writer.writerows(data_berita)

print("\nTotal artikel berhasil dikumpulkan:", len(data_berita))
print("File disimpan: dataset_katadata.csv")
