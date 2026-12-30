# PRODUCT REQUIREMENTS DOCUMENT (PRD)

## 1. Informasi Produk

| Item | Detail |
|---|---|
| Nama produk | BrainTumor AI — Brain MRI Classification Web |
| Jenis | Prototipe aplikasi web untuk proyek akhir individu Deep Learning |
| Versi dokumen | 2.0 — Web Edition |
| Status | Spesifikasi implementasi |
| Platform | Web browser (React) + inference API (FastAPI) |
| Model | Custom CNN (baseline) dan pretrained Vision Transformer (model utama) |
| Bahasa UI | Bahasa Indonesia |
| Deployment | Lokal diperbolehkan; hosting publik tidak diwajibkan |

## 2. Latar Belakang

Proyek penelitian membandingkan Custom CNN yang dilatih dari awal dengan pretrained Vision Transformer (ViT) untuk klasifikasi citra MRI otak ke empat label dataset: glioma, meningioma, no tumor, dan pituitary. Aplikasi web diperlukan untuk mendemonstrasikan checkpoint model hasil eksperimen dalam prototipe interaktif.

Aplikasi harus menjalankan inferensi menggunakan checkpoint yang benar-benar dihasilkan notebook. Aplikasi tidak boleh hanya menampilkan hasil statis atau prediksi acak. Preprocessing, urutan kelas, dan konfigurasi model harus konsisten dengan notebook.

## 3. Tujuan Produk

1. Menyediakan aplikasi web yang dapat dibuka melalui browser desktop maupun mobile.
2. Memungkinkan pengguna mengunggah citra MRI otak 2D dan melihat preview.
3. Menjalankan inferensi menggunakan checkpoint ViT dan/atau Custom CNN melalui backend Python.
4. Menampilkan label prediksi, skor keluaran untuk empat kelas, model yang digunakan, dan waktu proses.
5. Menyediakan mode perbandingan CNN vs. ViT pada gambar yang sama.
6. Menyediakan bukti pengujian aplikasi yang dapat diverifikasi dan dicocokkan dengan notebook.

## 4. Pengguna Sasaran dan Batas Penggunaan

- Mahasiswa/pemilik proyek untuk demonstrasi tugas.
- Dosen/penguji yang memeriksa alur input → preprocessing → inferensi → output.
- Pengguna demo yang ingin mencoba klasifikasi pada citra contoh.

Aplikasi adalah prototipe akademik/edukasi dan bukan perangkat medis. Aplikasi tidak ditujukan untuk diagnosis, penentuan terapi, atau pengambilan keputusan klinis.

## 5. Ruang Lingkup MVP

### 5.1 Termasuk

- Web frontend React + Vite + TypeScript + Tailwind CSS.
- Backend inference API menggunakan Python + FastAPI + PyTorch + Transformers.
- Upload satu citra MRI 2D melalui file picker atau drag-and-drop.
- Preview gambar sebelum analisis.
- Validasi tipe dan ukuran file.
- Pilihan model: ViT (default), CNN, dan Compare (kedua model).
- Inferensi nyata memakai dua checkpoint lokal.
- Output empat label dan skor masing-masing kelas.
- Tampilan ringkasan prediksi, model, dan durasi inferensi.
- Session history di browser selama tab/sesi berjalan; tidak perlu database persisten.
- Penanganan error file invalid, gambar rusak, backend tidak tersedia, dan model belum siap.
- Disclaimer akademik non-klinis.
- Dokumentasi setup, bukti tes, screenshot, serta video demo 2–3 menit.

### 5.2 Tidak termasuk

- APK atau aplikasi Android native.
- Diagnosis klinis, saran pengobatan, atau pengganti tenaga medis.
- DICOM, NIfTI, MRI volume 3D/multi-slice, segmentasi, atau deteksi lokasi tumor.
- Identifikasi pasien, rekam medis, akun/login, atau database cloud.
- Pelatihan ulang model dari aplikasi.
- Dataset training penuh disimpan di frontend atau dikirim ke browser.
- Hosting publik wajib.

## 6. Input dan Output

### 6.1 Input

- Satu citra MRI otak 2D.
- Format MVP: `.jpg`, `.jpeg`, `.png`.
- Batas ukuran upload awal: 10 MB, dapat diubah melalui konfigurasi backend.
- Gambar grayscale/RGB/RGBA diterima jika dapat didekode; backend mengonversinya menjadi RGB.
- Backend menolak file yang ekstensi/MIME-nya tidak sesuai atau tidak dapat dibaca sebagai gambar.

### 6.2 Kelas keluaran

| ID | Label internal | Nama tampilan |
|---:|---|---|
| 0 | `glioma` | Glioma |
| 1 | `meningioma` | Meningioma |
| 2 | `notumor` | No Tumor |
| 3 | `pituitary` | Pituitary |

Urutan kelas wajib dipertahankan. Jangan mengganti label atau urutan indeks saat membuat UI/API.

### 6.3 Output

- Prediksi kelas dengan skor tertinggi.
- Skor keluaran untuk setiap kelas dalam persen.
- Model yang digunakan (ViT, CNN, atau keduanya).
- Durasi inferensi backend.
- Pesan error yang dapat dipahami jika prediksi gagal.

Skor softmax adalah skor keluaran model. Skor tersebut bukan kepastian diagnosis dan tidak boleh disebut probabilitas klinis yang terkalibrasi.

## 7. User Flow

1. Pengguna membuka URL lokal aplikasi web melalui browser.
2. Halaman menampilkan nama aplikasi dan disclaimer non-klinis.
3. Pengguna memilih atau drag-and-drop gambar MRI.
4. Frontend memvalidasi tipe/ukuran dan menampilkan preview.
5. Pengguna memilih ViT, CNN, atau Compare. Default adalah ViT.
6. Pengguna menekan tombol **Analisis Gambar**.
7. Frontend mengirim gambar sebagai `multipart/form-data` ke FastAPI.
8. Backend memvalidasi file, mengubah ke RGB, melakukan preprocessing sesuai notebook, lalu menjalankan model.
9. Backend mengembalikan kelas dan skor empat kelas dalam JSON.
10. Frontend menampilkan hasil dan visualisasi skor; mode Compare menampilkan CNN dan ViT berdampingan.
11. Metadata hasil dapat ditampilkan dalam riwayat sesi browser. Gambar tidak disimpan permanen.

## 8. Persyaratan Fungsional

| ID | Persyaratan | Prioritas |
|---|---|---|
| FR-01 | Aplikasi menampilkan nama produk dan disclaimer non-klinis. | Must |
| FR-02 | Pengguna dapat memilih atau drag-and-drop satu gambar. | Must |
| FR-03 | Aplikasi menampilkan preview gambar sebelum inferensi. | Must |
| FR-04 | Frontend dan backend memvalidasi format, ukuran, dan konten gambar. | Must |
| FR-05 | Pengguna dapat memilih ViT, CNN, atau Compare; default ViT. | Must |
| FR-06 | Backend memuat checkpoint asli dan menjalankan inferensi. | Must |
| FR-07 | Backend memakai preprocessing dan pemetaan kelas yang sama dengan notebook. | Must |
| FR-08 | API mengembalikan label dan skor empat kelas untuk setiap model yang dijalankan. | Must |
| FR-09 | UI menampilkan label utama, empat skor kelas, model, dan waktu proses. | Must |
| FR-10 | Mode Compare menampilkan hasil ViT dan CNN untuk gambar yang sama. | Must |
| FR-11 | Aplikasi memiliki session history tanpa menyimpan gambar permanen. | Should |
| FR-12 | Aplikasi menampilkan error yang jelas untuk file invalid, server mati, timeout, dan model belum siap. | Must |
| FR-13 | Backend menyediakan health check dan informasi model. | Must |
| FR-14 | UI responsive untuk desktop dan mobile browser. | Should |

## 9. Persyaratan Non-Fungsional

- **Faithfulness:** checkpoint, preprocessing, urutan kelas, dan output sesuai notebook.
- **Reliability:** model dimuat sekali saat startup, tidak pada setiap request.
- **Privacy:** gambar diproses sementara; tidak disimpan secara permanen atau dikirim ke pihak ketiga.
- **Security:** batasi ukuran upload, validasi konten, batasi CORS ke origin yang diperlukan, jangan letakkan secret dalam frontend.
- **Usability:** alur upload → preview → analisis → hasil harus mudah dipahami.
- **Maintainability:** pisahkan komponen UI, API client, route backend, preprocessing, model loader, dan inference service.
- **Traceability:** dokumentasikan versi checkpoint, konfigurasi, hasil tes, dan screenshot.
- **Portability:** demo dapat dijalankan lokal tanpa layanan cloud wajib.

## 10. Kriteria Penerimaan

1. Backend `/api/v1/health` melaporkan status model berdasarkan hasil pemuatan checkpoint yang sebenarnya.
2. Backend dapat memuat checkpoint ViT dan CNN asli dari `backend/models/`.
3. Inferensi memakai gambar yang dikirim pengguna; tidak ada prediksi dummy atau statis.
4. Setiap model menghasilkan tepat empat skor dengan label mapping yang benar; jumlah softmax mendekati 1.
5. Dua gambar valid yang berbeda dapat diproses masing-masing.
6. File teks, gambar rusak, format yang tidak didukung, dan file terlalu besar ditolak dengan pesan jelas.
7. Frontend dapat mengunggah gambar, memilih model, dan menampilkan hasil dari API.
8. Mode Compare mengembalikan hasil dua model dari satu gambar yang sama.
9. Minimal tiga uji fungsional didokumentasikan: dua input valid berbeda dan satu input invalid.
10. Untuk sampel yang sama, hasil backend dibandingkan dengan notebook; top class harus konsisten dan selisih skor dicatat dengan toleransi terukur.
11. README menjelaskan instalasi dan cara menjalankan backend/frontend.
12. Tersedia screenshot input, proses, output, dan video demo 2–3 menit.

## 11. Hasil Eksperimen Acuan

Angka berikut merupakan hasil notebook pada test set (1.584 citra), bukan jaminan hasil untuk setiap gambar:

| Model | Accuracy | Macro Precision | Macro Recall | Macro F1 |
|---|---:|---:|---:|---:|
| Custom CNN | 71.02% | 70.84% | 70.83% | 69.80% |
| Pretrained ViT | 83.78% | 83.79% | 83.66% | 83.36% |

ViT menjadi model utama UI karena memperoleh metrik test lebih tinggi pada eksperimen ini. CNN dipertahankan sebagai baseline dan pembanding. Eksperimen yang tercatat menggunakan satu seed/configuration; jangan mengklaim signifikansi statistik atau superioritas universal.

## 12. Risiko dan Mitigasi

| Risiko | Mitigasi |
|---|---|
| Checkpoint tidak tersedia/tidak cocok | Validasi path, keys, class mapping, dan tensor shape saat startup. |
| Preprocessing berbeda dari notebook | Baca `image_size`, `image_mean`, `image_std` dari checkpoint dan buat regression test. |
| Konfigurasi ViT tidak tersedia | Gunakan konfigurasi arsitektur `google/vit-base-patch16-224-in21k` yang sesuai checkpoint; dokumentasikan kebutuhan cache/download config jika belum tersedia. |
| Backend tidak dapat diakses | Tampilkan pesan server tidak tersedia dan petunjuk menjalankan backend. |
| Perangkat hanya memiliki CPU | Sediakan CPU fallback dan tampilkan status/durasi inferensi. |
| Salah tafsir sebagai diagnosis | Tampilkan disclaimer di landing page dan result view. |
| File gambar berbahaya/besar | Periksa ukuran, MIME, decoder; proses di memori dan hindari penyimpanan. |

## 13. Deliverables Aplikasi

- Source code frontend web React.
- Source code backend FastAPI.
- Checkpoint lengkap CNN dan ViT atau tautan/lokasi model yang dapat diakses dosen.
- File dependensi dan README.
- Bukti tiga uji fungsional minimum.
- Screenshot input, proses, dan output.
- Video demo 2–3 menit (MP4 atau tautan yang dapat diakses dosen).

---

**Catatan kepatuhan tugas:** panduan dosen mengizinkan simulasi aplikasi web *atau* mobile; prototipe web lokal memenuhi pilihan platform selama model terlatih benar-benar terintegrasi dan dapat diuji.
