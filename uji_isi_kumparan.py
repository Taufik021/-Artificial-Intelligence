import requests
from bs4 import BeautifulSoup

url = "https://kumparan.com/kumparantekno/geng-hacker-hyflock-klaim-retas-90-juta-data-paspor-ri-dirjen-imigrasi-bantah-28eXdkkFQsG"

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
print(soup.title.get_text(strip=True) if soup.title else "Tidak ditemukan")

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