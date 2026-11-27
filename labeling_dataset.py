
import pandas as pd

# Membaca dataset
df = pd.read_csv("dataset_semua_rapi.csv")

print("Total artikel:", len(df))

# Mengisi label satu per satu
for i in range(len(df)):

    if pd.notna(df.loc[i, "label"]) and df.loc[i, "label"] in ["fakta", "hoaks", "perlu_verifikasi"]: 
        continue

    print("\n================================")
    print("Nomor:", i + 1)
    print("Judul:", df.loc[i, "judul"])
    print("Sumber:", df.loc[i, "sumber"])
    print("Isi:", str(df.loc[i, "isi"])[:500])

    print("\n1. Fakta (sudah terverifikasi benar)")
    print("2. Hoaks (sudah terbukti palsu)")
    print("3. Perlu verifikasi")

    pilihan = input("Pilih (1/2/3): ")

    if pilihan == "1":
        df.loc[i, "label"] = "fakta"
    elif pilihan == "2":
        df.loc[i, "label"] = "hoaks"
    else:
        df.loc[i, "label"] = "perlu_verifikasi"

    # Simpan setiap selesai satu artikel
    df.to_csv(
        "dataset_semua_rapi.csv",
        index=False,
        encoding="utf-8-sig"
    )

print("\nPelabelan selesai!")
