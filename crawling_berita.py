
import csv
import requests
from bs4 import BeautifulSoup

url = "https://www.antaranews.com/rss/terkini.xml"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers, timeout=20)
response.raise_for_status()

soup = BeautifulSoup(response.content, "xml")

berita = soup.find_all("item")
data_berita = []

print("Jumlah berita ditemukan:", len(berita))

for item in berita:
    judul = item.title.get_text(strip=True)
    link = item.link.get_text(strip=True)

    print("\nJudul:", judul)
    print("Link:", link)

    try:
        halaman = requests.get(link, headers=headers, timeout=20)
        halaman.raise_for_status()

        artikel = BeautifulSoup(halaman.content, "html.parser")

        isi = artikel.find("div", class_="post-content")

        if isi:
            teks = isi.get_text(separator=" ", strip=True)
            print("Isi berita:", teks[:500])

            data_berita.append({
                "judul": judul,
                "link": link,
                "isi": teks
            })
        else:
            print("Isi berita tidak ditemukan")

    except requests.RequestException as e:
        print("Gagal mengambil berita:", e)

# Menyimpan hasil crawling ke CSV
with open("dataset_berita.csv", "w", newline="", encoding="utf-8-sig") as file:
    kolom = ["judul", "link", "isi"]

    writer = csv.DictWriter(file, fieldnames=kolom)
    writer.writeheader()
    writer.writerows(data_berita)

print("\nJumlah berita berhasil disimpan:", len(data_berita))
print("File tersimpan: dataset_berita.csv")
