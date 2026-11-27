
import requests
import pandas as pd
from bs4 import BeautifulSoup
import time

url_rss = "https://www.cnbcindonesia.com/news/rss"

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

data = []
link_dikunjungi = set()

for item in items:
    judul = item.title.get_text(strip=True) if item.title else ""
    link = item.link.get_text(strip=True) if item.link else ""
    tanggal = item.pubDate.get_text(strip=True) if item.pubDate else ""

    if not link or link in link_dikunjungi:
        continue

    link_dikunjungi.add(link)

    try:
        hasil = requests.get(
            link,
            headers=headers,
            timeout=20
        )

        hasil.raise_for_status()

        halaman = BeautifulSoup(
            hasil.content,
            "html.parser"
        )

        paragraf = halaman.select("article p")

        isi = " ".join(
            p.get_text(" ", strip=True)
            for p in paragraf
        )

        if judul and len(isi) > 200:
            data.append({
                "judul": judul,
                "isi_berita": isi,
                "link": link,
                "tanggal": tanggal,
                "sumber": "CNBC Indonesia"
            })

            print("Berhasil:", judul)

        time.sleep(2)

    except Exception as e:
        print("Gagal:", link, e)

    if len(data) >= 100:
        break

df = pd.DataFrame(data)

df.to_csv(
    "dataset_cnbc.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nTotal artikel berhasil diambil:", len(df))
print("File disimpan: dataset_cnbc.csv")
