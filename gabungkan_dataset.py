import pandas as pd
import os

daftar_file = [
    "dataset_berita_rapi.csv",
    "dataset_cna.csv",
    "dataset_cnbc.csv",
    "dataset_cnn.csv",
    "dataset_katadata.csv",
    "dataset_liputan6.csv",
    "dataset_republika.csv",
    "dataset_kumparan.csv",
    "dataset_detik.csv",
    "dataset_tempo.csv"
]

total = 0

for file in daftar_file:
    if os.path.exists(file):
        df = pd.read_csv(file, encoding="utf-8-sig")

        print(f"{file}: {len(df)} artikel")

        total += len(df)
    else:
        print(f"{file}: BELUM ADA")

print("\n================================")
print("TOTAL SELURUH ARTIKEL:", total)
print("KEKURANGAN DARI TARGET 500:", max(0, 500 - total))