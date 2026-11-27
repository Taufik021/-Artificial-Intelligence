# Deteksi Berita Hoaks Berbahasa Indonesia Menggunakan TF-IDF dan Support Vector Machine

## 1. Pendahuluan

Berita hoaks merupakan informasi yang disajikan seolah fakta namun mengandung klaim palsu atau menyesatkan. Penyebaran hoaks dapat memengaruhi opini publik, sehingga diperlukan metode deteksi otomatis berbasis Natural Language Processing (NLP). Penelitian ini bertujuan membangun sistem klasifikasi teks untuk membedakan berita valid dan hoaks berbahasa Indonesia.

Tujuan penelitian adalah:

1. mengumpulkan dan mempersiapkan minimal 500 teks berita unik;
2. melakukan pembersihan dan representasi teks menggunakan TF-IDF;
3. melatih model Linear Support Vector Machine (SVM);
4. mengevaluasi model pada data uji yang terpisah dari data latih.

## 2. Metode Penelitian

### 2.1. Pengumpulan Data

Pengumpulan data dilakukan dengan crawling pada 27 November 2026. Data terdiri atas 250 artikel valid dan 250 artikel hoaks.

Sumber data valid adalah situs berita online berikut:

| Sumber | Jumlah |
|---|---:|
| Detik | 100 |
| CNBC Indonesia | 84 |
| ANTARA | 48 |
| CNA Indonesia | 18 |
| **Total** | **250** |

Data hoaks berasal dari 250 artikel yang telah diverifikasi sebagai salah oleh:

| Sumber | Jumlah |
|---|---:|
| TurnBackHoax.id | 250 |
| **Total** | **250** |

Pengumpulan dilakukan dengan menghormati situs melalui permintaan HTTP dengan batas waktu, `User-Agent`, jeda antarpermintaan, dan tidak mengumpulkan data pribadi. Skrip pencarian dan pemisahan dataset adalah `buat_dataset_hoaks_valid.py`. Dataset final disimpan pada `dataset_valid.csv` dan `dataset_hoaks.csv`.

### 2.2. Pembersihan Data

Teks dibentuk dari gabungan judul dan isi artikel. Tahap pembersihan meliputi:

1. pengubahan seluruh teks menjadi huruf kecil;
2. penghapusan URL;
3. penghapusan tanda baca dan karakter selain huruf serta angka;
4. penghapusan spasi berlebih;
5. penghapusan data duplikat berdasarkan URL dan teks;
6. pemfilteran teks yang terlalu pendek.

Dataset bersih disimpan pada `dataset_hoaks_valid_bersih.csv`.

### 2.3. Pemisahan Data

Dataset dibagi menjadi 80% data latih dan 20% data uji menggunakan `train_test_split` dengan parameter `test_size=0.20`, `random_state=42`, dan `stratify=y`. Pembagian menghasilkan 400 data latih dan 100 data uji. Data uji tidak digunakan saat pelatihan model.

### 2.4. Representasi TF-IDF

TF-IDF digunakan untuk mengubah teks menjadi representasi numerik. Kata dan frasa unigram-bigram dipertimbangkan dengan parameter `ngram_range=(1, 2)`. Parameter `min_df=2` membuang istilah yang terlalu jarang, sedangkan `max_df=0.95` membuang istilah yang muncul pada hampir seluruh dokumen.

### 2.5. Pemilihan Algoritma

Linear Support Vector Machine dipilih karena efektif untuk data teks berdimensi tinggi yang dihasilkan TF-IDF dan dapat membentuk batas pemisah yang baik pada masalah klasifikasi biner. LinearSVC juga relatif efisien untuk dataset berukuran menengah.

### 2.6. Evaluasi

Metrik yang digunakan meliputi akurasi, precision, recall, dan F1-score. Evaluasi utama dihitung pada data uji yang belum digunakan dalam proses pelatihan. Sebagai pengujian tambahan, validasi silang lima lipatan dilaksanakan pada data latih menggunakan F1-score makro.

## 3. Hasil dan Pembahasan

Hasil eksperimen diperoleh sebagai berikut:

| Metrik | Nilai |
|---|---:|
| Akurasi data uji | 1.0000 |
| Precision makro | 1.0000 |
| Recall makro | 1.0000 |
| F1-score makro | 1.0000 |
| F1-score validasi silang | 1.0000 |

Confusion matrix dan hasil prediksi lengkap disimpan pada `confusion_matrix_svm.csv` dan `hasil_prediksi_data_uji.csv`. Ringkasan metrik disimpan pada `hasil_evaluasi_svm.csv`, sedangkan model final disimpan pada `model_svm_tfidf.pkl`.

Hasil sempurna perlu ditafsirkan secara hati-hati. Data hoaks berasal terutama dari format artikel fact-check pada satu situs, sedangkan data valid berasal dari situs berita berbeda. Akibatnya, model dapat mempelajari pola sumber atau gaya penulisan tertentu, bukan hanya isi klaim hoaks. Oleh karena itu, hasil belum menjadi bukti bahwa model akan berperforma sama baiknya pada berita dari sumber atau topik baru.

Untuk meningkatkan generalisasi, penelitian lanjutan sebaiknya menyeimbangkan sumber pada kedua kelas, menambah artikel hoaks dan valid dari situs yang lebih beragam, melakukan pengujian pada sumber yang sama sekali tidak terlihat saat pelatihan, serta meminta anotator independen untuk memverifikasi label.

## 4. Kesimpulan

Penelitian berhasil membangun dataset klasifikasi berita hoaks berbahasa Indonesia sebanyak 500 teks unik dan model deteksi menggunakan TF-IDF serta Linear SVM. Pada pengujian awal, model memperoleh akurasi dan F1-score makro sebesar 1.0000 pada 100 data uji serta nilai validasi silang yang sama pada data latih. Hasil ini bersifat awal dan perlu diuji lebih lanjut menggunakan sumber yang beragam agar terhindar dari bias sumber dan gaya penulisan.

## Lampiran Perintah Eksekusi

```powershell
cd "D:\KULIAH\Teman\Selyyy"
python .\buat_dataset_hoaks_valid.py
python .\eksperimen_svm_hoaks.py
```
