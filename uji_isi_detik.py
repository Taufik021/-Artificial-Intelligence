import requests
from bs4 import BeautifulSoup

url = "https://news.detik.com/berita/d-8772225/kronologi-siswi-sma-di-malang-dijemput-pelaku-hingga-tewas-dikeroyok"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(
    url,
    headers=headers,
    timeout=20
)

print("Status:", response.status_code)

response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

print("\nJudul:")
print(soup.title.get_text(strip=True) if soup.title else "")

print("\nContoh isi artikel:\n")

paragraf = soup.find_all("p")

jumlah = 0

for p in paragraf:
    teks = p.get_text(" ", strip=True)

    if teks:
        print(teks)
        jumlah += 1

    if jumlah == 10:
        break

print("\nJumlah paragraf ditemukan:", jumlah)