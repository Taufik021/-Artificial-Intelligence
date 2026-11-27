import pandas as pd

# Membaca dataset utama
df = pd.read_csv("dataset_semua_rapi.csv")

# Memisahkan berdasarkan label
df_fakta = df[df["label"] == "fakta"]
df_hoaks = df[df["label"] == "hoaks"]
df_verifikasi = df[df["label"] == "perlu_verifikasi"]

# Menyimpan masing-masing dataset
df_fakta.to_csv("dataset_fakta.csv", index=False, encoding="utf-8-sig")
df_hoaks.to_csv("dataset_hoaks.csv", index=False, encoding="utf-8-sig")
df_verifikasi.to_csv("dataset_perlu_verifikasi.csv", index=False, encoding="utf-8-sig")

print("Pemisahan dataset berhasil!")
print("Total fakta:", len(df_fakta))
print("Total hoaks:", len(df_hoaks))
print("Total perlu verifikasi:", len(df_verifikasi))