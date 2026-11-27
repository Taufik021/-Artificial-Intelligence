# Deteksi Berita Hoaks Berbahasa Indonesia Menggunakan NLP dan SVM

Dokumentasi proyek Ujian Tengah Semester (UTS) Mata Kuliah Artificial Intelligence. Proyek ini melakukan klasifikasi teks berita berbahasa Indonesia ke dalam dua kelas, yaitu **valid** dan **hoaks**, menggunakan representasi TF-IDF dan algoritma Linear Support Vector Machine (SVM).

## Pemetaan terhadap ketentuan UTS

### 1. Topik NLP

Topik penelitian adalah **klasifikasi teks untuk mendeteksi berita hoaks berbahasa Indonesia**. Masukan model berupa gabungan judul dan isi artikel; keluaran model berupa salah satu kelas `valid` atau `hoaks`.

Notebook utama yang memuat uraian dan eksperimen:

- [`uts_deteksi_hoaks_svm.ipynb`](uts_deteksi_hoaks_svm.ipynb)

### 2. Algoritma dan alasan pemilihan

Tahapan representasi dan klasifikasi:

1. **TF-IDF** mengubah teks menjadi fitur numerik berdasarkan kepentingan kata atau frasa dalam dokumen.
2. **Unigram dan bigram** digunakan agar model dapat mempertimbangkan kata tunggal maupun pasangan kata.
3. **Linear Support Vector Machine (`LinearSVC`)** digunakan untuk memisahkan dua kelas berita.

SVM linear dipilih karena bekerja baik pada data teks yang memiliki banyak fitur dan matriks fitur sparse, serta relatif efisien untuk ukuran dataset ini. TF-IDF dan SVM diletakkan dalam satu `Pipeline`, sehingga transformasi TF-IDF dipelajari dari data latih ketika model di-fit dan tidak di-fit pada data uji.

### 3. Dataset, sumber, tanggal, dan jumlah

Dataset yang digunakan terdiri dari **500 artikel dengan URL unik**:

| Label | Jumlah | Sumber |
|---|---:|---|
| Valid | 250 | Detik (100), CNBC Indonesia (84), ANTARA (48), CNA Indonesia (18) |
| Hoaks | 250 | TurnBackHoax.id (250) |
| **Total** | **500** |  |

Tanggal pengambilan yang dicatat pada metadata proyek adalah **27 November 2026**. Rincian jumlah dan tanggal tercatat ada pada [`metadata_pengumpulan.csv`](metadata_pengumpulan.csv). Dataset berada pada:

- [`dataset_valid.csv`](dataset_valid.csv)
- [`dataset_hoaks.csv`](dataset_hoaks.csv)
- [`dataset_perlu_verifikasi.csv`](dataset_perlu_verifikasi.csv) — saat ini hanya berisi header, tidak ada artikel.

Skrip yang digunakan untuk membentuk dataset adalah [`buat_dataset_hoaks_valid.py`](buat_dataset_hoaks_valid.py). Skrip tersebut membaca artikel valid dari dataset berita yang sudah ada dan mengambil artikel pemeriksaan fakta dari TurnBackHoax.id. Notebook analisis membaca berkas CSV lokal dan tidak melakukan crawling ulang.

#### Catatan penting mengenai label dan kualitas dataset

Label `hoaks` berasal dari artikel pemeriksaan fakta TurnBackHoax.id. Namun, label `valid` pada dataset ini **ditetapkan berdasarkan sumber media berita**, bukan berdasarkan pemeriksaan manual bahwa setiap klaim artikel telah diverifikasi benar. Media yang bereputasi pun dapat memuat klaim yang belum terverifikasi atau mengutip pihak lain.

Selain itu, kelas valid dan hoaks berasal dari kelompok sumber yang berbeda: berita valid dari empat media, sedangkan artikel hoaks dari TurnBackHoax.id. Ini dapat menimbulkan **bias sumber**: model mungkin belajar mengenali gaya penulisan atau situs, bukan kebenaran isi berita. Sebelum menarik kesimpulan ilmiah atau menyerahkan hasil sebagai detektor hoaks yang sahih, label valid perlu diverifikasi per artikel dan dataset sebaiknya diseimbangkan berdasarkan sumber.

Pengambilan data harus mengikuti ketentuan penggunaan masing-masing situs. Dataset berisi artikel publik; proyek ini tidak memerlukan maupun mengumpulkan data pribadi.

### 4. Pembersihan, eksperimen, dan evaluasi

Notebook melakukan langkah-langkah berikut:

1. Membaca file CSV valid dan hoaks.
2. Menggabungkan judul dan isi artikel.
3. Mengubah teks menjadi huruf kecil, menghapus URL, tanda baca, dan spasi berlebih.
4. Menghapus data tanpa judul/isi, URL duplikat, teks duplikat, serta teks yang terlalu pendek.
5. Membagi data secara stratified menjadi **80% data latih** dan **20% data uji** menggunakan `random_state=42`.
6. Melatih pipeline TF-IDF dan LinearSVC hanya menggunakan data latih.
7. Mengukur hasil pada data uji yang tidak digunakan untuk pelatihan.
8. Menghitung validasi silang lima lipatan hanya pada data latih.

Metrik yang dihitung:

- **Accuracy**: proporsi prediksi yang benar.
- **Precision makro**: ketepatan prediksi yang dirata-ratakan secara seimbang pada kedua kelas.
- **Recall makro**: proporsi contoh dari masing-masing kelas yang berhasil ditemukan.
- **F1-score makro**: rata-rata harmonik precision dan recall tiap kelas.
- **Confusion matrix**: jumlah prediksi benar dan salah menurut kelas aktual dan prediksi.

Dalam eksekusi terakhir, 500 data menghasilkan pembagian 400 data latih dan 100 data uji. Metrik yang tercatat pada [`hasil_evaluasi_svm.csv`](hasil_evaluasi_svm.csv) adalah accuracy, precision makro, recall makro, dan F1 makro sebesar **1.0000**; F1 makro validasi silang pada data latih juga **1.0000**. Hasil sempurna ini **bukan bukti performa umum yang terjamin**. Bias sumber dan kualitas label yang diterangkan di atas dapat membuat skor terlalu optimistis.

## Berkas proyek

| Berkas | Kegunaan |
|---|---|
| [`uts_deteksi_hoaks_svm.ipynb`](uts_deteksi_hoaks_svm.ipynb) | Notebook utama: pemetaan soal, metadata, pembersihan, pelatihan, dan evaluasi |
| [`buat_dataset_hoaks_valid.py`](buat_dataset_hoaks_valid.py) | Skrip pembentukan dataset valid dan hoaks |
| [`eksperimen_svm_hoaks.py`](eksperimen_svm_hoaks.py) | Versi skrip Python untuk menjalankan preprocessing dan eksperimen di luar notebook |
| [`dataset_valid.csv`](dataset_valid.csv) | 250 artikel berlabel valid |
| [`dataset_hoaks.csv`](dataset_hoaks.csv) | 250 artikel berlabel hoaks |
| [`dataset_perlu_verifikasi.csv`](dataset_perlu_verifikasi.csv) | Berkas kosong selain header untuk artikel yang perlu verifikasi |
| [`metadata_pengumpulan.csv`](metadata_pengumpulan.csv) | Rincian sumber, jumlah data, dan tanggal pengambilan |
| `dataset_hoaks_valid_bersih.csv` | Dataset hasil pembersihan, dibuat saat notebook dijalankan |
| `hasil_evaluasi_svm.csv` | Metrik evaluasi agregat |
| `classification_report_svm.csv` | Precision, recall, F1-score, dan support per kelas |
| `confusion_matrix_svm.csv` | Confusion matrix model |
| `hasil_prediksi_data_uji.csv` | Label aktual dan prediksi untuk setiap data uji |
| `model_svm_tfidf.pkl` | Pipeline TF-IDF dan SVM yang sudah dilatih |

## Menjalankan notebook

Simpan notebook dan file dataset dalam folder yang sama. Dari terminal, masuk ke folder proyek dan instal pustaka yang diperlukan:

```powershell
cd "D:\KULIAH\Teman\Selyyy"
python -m pip install pandas scikit-learn jupyter
jupyter notebook
```

Kemudian buka `uts_deteksi_hoaks_svm.ipynb` dan jalankan semua cell dari atas ke bawah. Notebook membaca kedua file CSV lokal dan menghasilkan dataset bersih, laporan evaluasi, confusion matrix, prediksi data uji, dan model di folder proyek yang sama.

Untuk menjalankan versi skrip Python (tanpa notebook):

```powershell
cd "D:\KULIAH\Teman\Selyyy"
python -m pip install pandas scikit-learn
python .\eksperimen_svm_hoaks.py
```

## Pengembangan yang disarankan

Sebelum hasil digunakan untuk mendukung kesimpulan penelitian:

1. Verifikasi setiap label valid terhadap isi dan klaim artikel; jangan menyamakan “berasal dari media berita” dengan “setiap klaim telah terbukti benar”.
2. Pastikan artikel yang diberi label hoaks memang merupakan artikel yang memuat klaim hoaks, bukan hanya artikel pemeriksaan fakta yang menjelaskan klaim tersebut. Isi artikel fact-check dapat berbeda bentuknya dari berita hoaks asli yang ingin dideteksi.
3. Tambahkan contoh valid dan hoaks dari beragam sumber yang sama agar model tidak dapat mengandalkan identitas sumber.
4. Gunakan anotasi independen atau sumber pemeriksaan fakta yang jelas, dan dokumentasikan cara menyelesaikan perbedaan label.
5. Pertimbangkan pembagian train/test berdasarkan sumber atau waktu sebagai pengujian tambahan untuk menguji generalisasi.
6. Perbarui tanggal, jumlah data, dan hasil evaluasi pada laporan jika dataset atau kode diubah.

