
import csv
import requests
import feedparser
from bs4 import BeautifulSoup

url_rss = "https://lapi.kumparan.com/v2.0/rss/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

feed = feedparser.parse(url_rss)

print("Jumlah artikel ditemukan:", len(feed.entries))

data = []

for artikel in feed.entries:
    link = artikel.get("link", "")
    judul = artikel.get("title", "")

    try:
        response = requests.get(
            link,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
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
                "sumber": "Kumparan",
                "link": link
            })

            print("Berhasil:", judul)

        else:
            print("Isi kosong:", link)

    except Exception as e:
        print("Gagal:", link, e)

with open(
    "dataset_kumparan.csv",
    "w",
    newline="",
    encoding="utf-8-sig"
) as file:

    kolom = [
        "judul",
        "isi",
        "sumber",
        "link"
    ]

    writer = csv.DictWriter(
        file,
        fieldnames=kolom
    )

    writer.writeheader()
    writer.writerows(data)

print("\nTotal artikel berhasil diambil:", len(data))
print("File disimpan: dataset_kumparan.csv")
