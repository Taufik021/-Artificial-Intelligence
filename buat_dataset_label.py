
import pandas as pd

# Daftar file CSV sumber
file_csv = [
    "dataset_berita_rapi.csv",
    "dataset_cna.csv",
    "dataset_cnbc.csv",
    "dataset_cnn.csv",
    "dataset_detik.csv",
    "dataset_katadata.csv",
    "dataset_kumparan.csv",
    "dataset_liputan6.csv",
    "dataset_republika.csv"
]

semua_data = []

# Membaca setiap dataset
for file in file_csv:
    df = pd.read_csv(file)
    semua_data.append(df)

    print(f"{file}: {len(df)} artikel")

# Menggabungkan seluruh data
dataset = pd.concat(semua_data, ignore_index=True)

# Menambahkan kolom label kosong
dataset["label"] = ""

# Menyimpan hasil
dataset.to_csv(
    "dataset_semua.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n==============================")
print("TOTAL ARTIKEL:", len(dataset))
print("FILE: dataset_semua.csv")
print("==============================")
