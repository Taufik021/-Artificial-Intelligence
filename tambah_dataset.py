
import pandas as pd
import requests
from bs4 import BeautifulSoup
import time

# Nama file dataset
FILE_DATASET = "dataset_berita.csv"

# Header permintaan
headers = {
    "User-Agent": "Mozilla/5.0"
}

# Sumber RSS berita
rss_sumber = {
    "Kompas": "https://www.kompas.com/getrss/nasional",
    "Detik": "https://news.detik.com/berita/rss"
}


# Fungsi mengambil isi artikel
def ambil_isi_artikel(link):

    try:
        response = requests.get(
            link,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        artikel = BeautifulSoup(
            response.content,
            "html.parser"
        )

        paragraf = artikel.find_all("p")

        isi = " ".join(
            p.get_text(" ", strip=True)
            for p in paragraf
        )

        return isi

    except requests.RequestException as e:
        print("Gagal mengambil artikel:", e)
        return ""


# Fungsi crawling RSS
def crawling_rss(nama_sumber, url_rss):

    print(f"\n=== Crawling {nama_sumber} ===")

    berita_baru = []

    try:
        response = requests.get(
            url_rss,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.content,
            "xml"
        )

        items = soup.find_all("item")

        print("Jumlah berita ditemukan:", len(items))

        for item in items:

            tag_judul = item.find("title")
            tag_link = item.find("link")

            if not tag_judul or not tag_link:
                continue

            judul = tag_judul.get_text(strip=True)
            link = tag_link.get_text(strip=True)

            print("\nJudul:", judul)

            isi = ambil_isi_artikel(link)

            if len(isi) > 200:

                berita_baru.append({
                    "judul": judul,
                    "link": link,
                    "isi": isi
                })

                print("Berhasil mengambil isi artikel")

            else:
                print("Isi artikel tidak ditemukan")

            time.sleep(2)

    except requests.RequestException as e:
        print("Gagal mengambil RSS:", e)

    return berita_baru


# PROGRAM UTAMA
if __name__ == "__main__":

    # Membaca dataset lama
    df_lama = pd.read_csv(FILE_DATASET)

    print("Jumlah dataset lama:", len(df_lama))

    data_tambahan = []

    # Crawling semua sumber RSS
    for nama, url in rss_sumber.items():

        hasil = crawling_rss(nama, url)

        data_tambahan.extend(hasil)

    # Mengubah data tambahan menjadi DataFrame
    df_baru = pd.DataFrame(
        data_tambahan,
        columns=["judul", "link", "isi"]
    )

    # Menggabungkan dataset lama dan baru
    df_gabungan = pd.concat(
        [df_lama, df_baru],
        ignore_index=True
    )

    # Menghapus data duplikat
    df_gabungan = df_gabungan.drop_duplicates(
        subset=["link"],
        keep="first"
    )

    # Menghapus data kosong
    df_gabungan = df_gabungan.dropna(
        subset=["judul", "link", "isi"]
    )

    # Menyimpan dataset
    df_gabungan.to_csv(
        FILE_DATASET,
        index=False,
        encoding="utf-8-sig"
    )

    print("\n=== HASIL CRAWLING ===")
    print("Data lama:", len(df_lama))
    print("Data tambahan berhasil diambil:", len(df_baru))
    print("Total dataset setelah penggabungan:", len(df_gabungan))
    print("File tersimpan:", FILE_DATASET)
