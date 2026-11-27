
import pandas as pd

# Membaca dataset utama
df = pd.read_csv("dataset_semua_rapi.csv")

# Membuat 3 file CSV
df.to_csv("dataset_semua.csv", index=False, encoding="utf-8-sig")

df[df["label"] == "hoaks"].to_csv(
    "dataset_hoaks.csv", index=False, encoding="utf-8-sig"
)

df[df["label"] == "fakta"].to_csv(
    "dataset_valid.csv", index=False, encoding="utf-8-sig"
)

print("Berhasil membuat 3 dataset!")
print("Semua artikel:", len(df))
print("Artikel hoaks:", (df["label"] == "hoaks").sum())
print("Artikel valid:", (df["label"] == "fakta").sum())
