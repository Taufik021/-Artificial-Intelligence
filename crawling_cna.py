import requests
import csv
import feedparser
from bs4 import BeautifulSoup

url_rss = "https://www.cna.id/api/v1/rss-outbound-feed?_format=xml"

headers = {
    "User-Agent": "Mozilla/5.0"
}

feed = feedparser.parse(url_rss)

data = []

for artikel in feed.entries:

    link = artikel.get("link", "")

    try:
        response = requests.get(
            link,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        judul = soup.title.get_text(strip=True) if soup.title else ""

        isi_artikel = soup.find("article")

        if isi_artikel:
            paragraf = isi_artikel.find_all("p")
        else:
            paragraf = soup.find_all("p")

        isi = " ".join(
            p.get_text(" ", strip=True)
            for p in paragraf
            if p.get_text(strip=True)
        )

        if not isi:
            print("Isi kosong:", judul)
            continue

        data.append({
            "judul": judul,
            "isi": isi,
            "sumber": "CNA Indonesia",
            "link": link
        })

        print("Berhasil:", judul)

    except Exception as e:
        print("Gagal:", link, e)

with open(
    "dataset_cna.csv",
    "w",
    newline="",
    encoding="utf-8-sig"
) as file:

    kolom = ["judul", "isi", "sumber", "link"]

    writer = csv.DictWriter(file, fieldnames=kolom)
    writer.writeheader()
    writer.writerows(data)

print("\nTotal artikel berhasil diambil:", len(data))
print("File disimpan: dataset_cna.csv")