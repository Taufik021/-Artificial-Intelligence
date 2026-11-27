
import csv
import requests
from bs4 import BeautifulSoup
import feedparser

url_rss = "https://news.republika.co.id/rss"

headers = {
    "User-Agent": "Mozilla/5.0"
}

feed = feedparser.parse(url_rss)

print("Jumlah artikel dari RSS:", len(feed.entries))

data = []

for artikel in feed.entries:
    link = artikel.link

    try:
        response = requests.get(
            link,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        judul = (
            artikel.title
            if hasattr(artikel, "title")
            else ""
        )

        paragraf = soup.find_all("p")

        isi = " ".join(
            p.get_text(" ", strip=True)
            for p in paragraf
            if p.get_text(strip=True)
        )

        if judul and isi:
            data.append({
                "judul": judul,
                "isi": isi,
                "sumber": "Republika",
                "link": link
            })

            print("Berhasil:", judul)
        else:
            print("Isi kosong:", link)

    except Exception as e:
        print("Gagal:", link, e)

with open(
    "dataset_republika.csv",
    "w",
    newline="",
    encoding="utf-8-sig"
) as file:

    kolom = ["judul", "isi", "sumber", "link"]

    writer = csv.DictWriter(
        file,
        fieldnames=kolom
    )

    writer.writeheader()
    writer.writerows(data)

print("\nTotal artikel berhasil diambil:", len(data))
print("File disimpan: dataset_republika.csv")
