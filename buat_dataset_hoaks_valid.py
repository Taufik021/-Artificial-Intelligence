import time

import pandas as pd
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


MAIN = "dataset_semua_rapi.csv"
HEADERS = {"User-Agent": "Mozilla/5.0"}


df = pd.read_csv(MAIN, encoding="utf-8-sig").drop_duplicates(subset=["link"]).copy()

valid = df[
    df["label"]
    .fillna("")
    .astype(str)
    .str.lower()
    .isin(["", "fakta", "perlu_verifikasi"])
].copy()
valid["label"] = "fakta"
valid = valid.head(250).copy()

session = requests.Session()
links = []

page = 1
while len(set(links)) < 250 and page <= 30:
    url = f"https://turnbackhoax.id/articles?page={page}"
    response = session.get(url, headers=HEADERS, timeout=30)

    if response.status_code != 200:
        page += 1
        continue

    soup = BeautifulSoup(response.text, "html.parser")
    for anchor in soup.select("a[href]"):
        href = anchor.get("href", "")
        if "/articles/" not in href:
            continue

        link = urljoin(url, href)
        if link not in set(links):
            links.append(link)

    page += 1
    time.sleep(0.15)

hoax = []

for link in links:
    if len(hoax) >= 250:
        break

    try:
        response = session.get(link, headers=HEADERS, timeout=30)
        if response.status_code != 200:
            continue

        soup = BeautifulSoup(response.text, "html.parser")
        heading = soup.find("h1")
        title = heading.get_text(" ", strip=True) if heading else ""
        if not title:
            continue

        paragraphs = []
        selectors = (
            'article p, .article p, .post p, main p, '
            'div[itemprop="articleBody"] p'
        )
        for paragraph in soup.select(selectors):
            text = paragraph.get_text(" ", strip=True)
            if len(text) > 30:
                paragraphs.append(text)

        text = " ".join(paragraphs)
        if len(text) < 150:
            paragraphs = []
            for paragraph in soup.find_all("p"):
                paragraph_text = paragraph.get_text(" ", strip=True)
                if len(paragraph_text) > 30:
                    paragraphs.append(paragraph_text)
            text = " ".join(paragraphs)

        if len(text) < 150:
            continue

        time_element = soup.find("time")
        tanggal = time_element.get("datetime", "") if time_element else ""

        hoax.append(
            {
                "judul": title,
                "link": link,
                "isi": text,
                "sumber": "TurnBackHoax.id",
                "tanggal": tanggal,
                "label": "hoaks",
            }
        )
        time.sleep(0.20)
    except requests.RequestException:
        continue

if len(hoax) < 250:
    raise RuntimeError(f"Hanya berhasil mengambil {len(hoax)} data hoaks")

hoax_df = pd.DataFrame(hoax)

valid.to_csv("dataset_valid.csv", index=False, encoding="utf-8-sig")
hoax_df.to_csv("dataset_hoaks.csv", index=False, encoding="utf-8-sig")
pd.DataFrame(columns=df.columns).to_csv(
    "dataset_perlu_verifikasi.csv",
    index=False,
    encoding="utf-8-sig",
)

print(
    {
        "valid": len(valid),
        "hoaks": len(hoax_df),
        "perlu_verifikasi": 0,
    }
)
