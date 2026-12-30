# BrainTumor AI — Aplikasi Web Lokal

Prototipe akademik klasifikasi citra MRI otak menggunakan checkpoint penelitian **Custom CNN** dan **Pretrained ViT**. FastAPI/PyTorch dan React/Vite/TypeScript/Tailwind berjalan di komputer yang sama. Sesuai instruksi terakhir pemilik, tidak menggunakan hosting Vercel maupun Supabase.

> Prototipe akademik untuk klasifikasi citra pada dataset penelitian; bukan alat diagnosis klinis.

## Mengambil dari GitHub

Repo private: `IqbalMaulMaul/AppBrainTumorDeepLearning`. Kedua checkpoint asli disimpan dengan Git LFS; akses akun yang memiliki izin repo diperlukan.

```powershell
git lfs install
git clone https://github.com/IqbalMaulMaul/AppBrainTumorDeepLearning.git
cd AppBrainTumorDeepLearning
git lfs pull
```

Pastikan file `.pth` terunduh penuh, bukan hanya pointer LFS, sebelum menjalankan backend. Dependensi terpasang, file `.env` lokal dan salinan pengumpulan `aplikasi/` tidak masuk Git; paket pengumpulan dapat dibuat kembali dengan skrip di bagian Pengumpulan.

## Menjalankan di komputer ini

Dependensi sudah terpasang dan kedua checkpoint asli tersedia. Dari folder yang berisi README ini:

```powershell
python run_local.py
```

Alternatif Windows: klik dua kali `run_local.bat`. Buka **http://127.0.0.1:5173** setelah backend siap. Dokumentasi API: **http://127.0.0.1:8000/docs**. Tekan Ctrl+C di terminal peluncur untuk menghentikan kedua server. Jika port masih dipakai sesi sebelumnya, hentikan sesi tersebut terlebih dahulu.

## Instalasi bersih

Versi yang diuji: Python 3.13.7, Node.js 22.18.0, PyTorch 2.10.0 CPU, torchvision 0.25.0, Transformers 5.2.0. Gunakan Python 3.11+ yang didukung dependensi; Python 3.13 direkomendasikan agar sesuai lingkungan pengujian.

Jalankan dari folder proyek melalui PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install torch==2.10.0 torchvision==0.25.0 --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
npm --prefix frontend ci
.\.venv\Scripts\python.exe run_local.py
```

Instalasi dependensi memerlukan internet. Setelah instalasi, inferensi tidak memerlukan unduhan model atau cloud. Untuk CUDA, pasang torch/torchvision sesuai perangkat melalui petunjuk resmi PyTorch; jalur CUDA belum diuji di komputer ini.

Checkpoint lengkap yang disertakan:

- `backend/models/custom_cnn_brain_mri.pth` — 4.723.941 byte.
- `backend/models/pretrained_vit_brain_mri.pth` — 343.291.421 byte.

Model dimuat sekali saat startup dengan strict state dictionary loading. Metadata kelas, ukuran citra dan normalisasi divalidasi. ViT dibangun dari konfigurasi arsitektur lokal; seluruh bobot berasal dari checkpoint pemilik. CNN mengikuti arsitektur notebook.

## Alternatif dua terminal

Backend:

```powershell
cd backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Frontend:

```powershell
cd frontend
npm run dev
```

Gunakan interpreter virtual environment bila melakukan instalasi bersih. Kedua server bind ke `127.0.0.1` untuk demo lokal.

## Konfigurasi

Default langsung dapat digunakan; menyalin `.env.example` bersifat opsional.

| Lokasi | Variabel | Default / fungsi |
|---|---|---|
| `backend/.env` | `MODEL_DIR` | `models`, relatif terhadap backend; path absolut diterima. |
| `backend/.env` | `DEVICE` | `auto`, alternatif `cpu`/`cuda`, dengan fallback CPU. |
| `backend/.env` | `MAX_UPLOAD_MB` | `10` MB per gambar. |
| `backend/.env` | `MAX_IMAGE_PIXELS` | `16000000` pixel untuk membatasi decoder. |
| `backend/.env` | `TORCH_THREADS` | `4` thread CPU. |
| `backend/.env` | `CORS_ORIGINS` | `http://127.0.0.1:5173,http://localhost:5173`. |
| `frontend/.env.local` | `VITE_API_BASE_URL` | `http://127.0.0.1:8000`; restart Vite setelah diubah. |

Host/port ditentukan argumen peluncur, bukan variabel `HOST`/`PORT` dalam env.

## Alur aplikasi

1. Unggah/drag-and-drop satu JPG/JPEG/PNG atau pilih MRI A/B yang disediakan pemilik.
2. Periksa preview, pilih ViT (default), CNN, atau Compare.
3. Tekan **Analisis Gambar**; lihat kelas keluaran, empat skor, dan durasi inferensi.
4. Compare memproses citra yang sama dengan kedua model. Hasil label antar-model boleh berbeda.
5. Riwayat maksimal 20 hasil disimpan dalam memori tab; refresh mengosongkannya.

Urutan kelas: `glioma`, `meningioma`, `notumor`, `pituitary`. Skor softmax bukan probabilitas klinis terkalibrasi. Model tidak memverifikasi bahwa input merupakan MRI otak dan tidak melokalisasi tumor.

## API dan privasi

| Endpoint | Input | Output |
|---|---|---|
| `GET /api/v1/health` | — | Readiness aktual, device, batas upload; `degraded` jika pemuatan model tidak lengkap. |
| `GET /api/v1/models` | — | Metadata aman, urutan kelas, ukuran, hash checkpoint, readiness. |
| `POST /api/v1/predict` | Multipart `image` dan `model=vit`/`cnn` | Prediksi nyata satu model. |
| `POST /api/v1/compare` | Multipart `image` | Hasil `vit` dan `cnn` dari citra sama. |

Error: 400 gambar kosong/rusak/resolusi berlebih; 413 file/body terlalu besar; 415 format/ekstensi/MIME tidak sesuai; 422 field/model invalid; 503 model belum siap; 500 kegagalan inferensi dengan pesan aman.

Gambar tidak disimpan permanen. Multipart dapat memakai file spool sementara framework yang ditutup setelah request. Nama file hanya ditampilkan untuk preview, tidak dimasukkan ke riwayat. Data tidak dikirim ke pihak ketiga; font dan gambar uji disajikan lokal.

## Tes dan bukti

```powershell
cd backend
python -m pytest -q --junitxml=../evidence/test_results/backend_tests.xml
python tests/verify_notebook.py
```

Setelah kedua server berjalan, melalui terminal lain:

```powershell
cd frontend
npx playwright install ffmpeg
npm run test:e2e
node scripts/check-layout.mjs
npm run build
```

Tes browser menggunakan Chrome terpasang dengan mode headless. Hasil pada 30 Desember 2026:

- **20 tes backend lulus**: checkpoint asli, kedua model, dua gambar, file invalid, batas upload, grayscale/RGBA, metadata invalid dan CORS.
- **6 tes browser lulus**: tiga alur di masing-masing desktop dan mobile.
- **7 viewport** diperiksa, termasuk 375px, tablet dan landscape; tidak ditemukan overflow horizontal atau masalah kontras teks halaman awal dalam pemeriksaan terkomputasi. Skip link dan reduced motion lolos.
- **4 perbandingan API–fungsi notebook** lulus pada CPU float32, attention eager; kelas sama dan selisih skor maksimum terukur **0.0**. Ini tidak menetapkan toleransi pada GPU/perangkat lain.
- Build produksi frontend berhasil; versi dependency frontend dikunci dalam `package-lock.json`.

Detail: `evidence/test_results/FUNCTIONAL_TESTS.md` dan JSON/XML pendamping. Notebook tidak dilatih atau dijalankan ulang seluruhnya; uji konsistensi menjalankan definisi transform/fungsi inferensi asli notebook dengan checkpoint dan gambar yang sama.

Screenshot input/proses/output: `evidence/screenshots/`. Video aktual tanpa audio **2 menit 14 detik**: `evidence/video/video_demo.mp4`. Daftar adegan: `evidence/video/timeline.json`.

## Pengumpulan

Folder `aplikasi/` adalah salinan lokal untuk struktur pengumpulan dosen, berisi source, kedua checkpoint, README, bukti tes, screenshot dan `video_demo.mp4`; tanpa node_modules, cache, atau `.env` lokal. Folder ini tidak dilacak Git. Untuk membuat atau memperbaruinya:

```powershell
python scripts/prepare_submission.py
```

Arsip akhir mata kuliah tetap membutuhkan NIM/nama, dataset atau instruksi akses, notebook, artikel JICHI dan sumbernya sesuai `docs/SUBMISSION_MAPPING.md`. PDF/sumber artikel belum tersedia di workspace ini; paket aplikasi tidak menggantikannya.
