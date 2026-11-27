import requests
from bs4 import BeautifulSoup

url = "https://www.cna.id/lifestyle/chow-yun-fat-aturan-ketat-selfie-bareng-bigbang-gdragon-53491"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(
    url,
    headers=headers,
    timeout=20
)

print("Status:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

print("Judul:", soup.title.get_text(strip=True))

paragraf = soup.find_all("p")

print("\nIsi artikel:\n")

for p in paragraf:
    teks = p.get_text(" ", strip=True)

    if teks:
        print(teks)