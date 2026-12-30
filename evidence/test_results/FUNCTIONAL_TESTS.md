# Hasil uji fungsional aktual

Tanggal: 30 Desember 2026 (Asia/Jakarta).

Lingkungan: Windows, Python 3.13.7, torch 2.10.0+cpu, torchvision 0.25.0+cpu, Transformers 5.2.0, CPU float32 dengan eager attention. Kedua checkpoint asli dimuat secara strict.

## Skenario wajib

| ID | Input | Ekspektasi | Hasil aktual | Status |
|---|---|---|---|---|
| F-01 | `sample_glioma.jpg` | Inferensi aktual dua model, empat skor, jumlah skor mendekati 1 | CNN: Meningioma (55.28%), 89.679 ms; VIT: Meningioma (74.30%), 434.181 ms | PASS |
| F-02 | `sample_pituitary.jpg` | Inferensi aktual dua model, empat skor, jumlah skor mendekati 1 | CNN: Pituitary (86.01%), 79.029 ms; VIT: Pituitary (92.24%), 293.955 ms | PASS |
| F-03 | `invalid.txt`, berisi teks | File unsupported ditolak | HTTP 415 dengan pesan format tidak didukung | PASS |

Nama gambar merupakan nama berkas dari pemilik; uji ini memverifikasi fungsi inferensi, bukan ground-truth klinis atau akurasi per gambar. Waktu proses di atas adalah satu pengukuran, bukan benchmark.

## Konsistensi notebook

Definisi ConvBlock, CustomCNN, eval_transform, model_logits, dan predict_single_image diambil dari AST source notebook asli. Model referensi terpisah dibangun dengan checkpoint sama; konfigurasi ViT referensi berasal dari config resmi google/vit-base-patch16-224-in21k yang disimpan di research/experiment_results/vit_base_config.json.

Empat perbandingan pada dua citra dan dua model menghasilkan kelas identik serta selisih skor maksimum terukur 0.0. Pemeriksaan menggunakan kesamaan persis pada lingkungan CPU/presisi yang sama; belum mengukur toleransi di GPU atau perangkat lain. Notebook tidak dilatih ulang dan accuracy seluruh test set tidak dievaluasi ulang.

Bukti angka lengkap, seluruh skor, SHA-256 checkpoint/input, dan versi library: `notebook_consistency.json`.

## Tes otomatis lainnya

- `backend_tests.xml`: 20 tes lulus, tidak ada failure/error; mencakup API, kedua model asli, invalid/corrupt/oversized upload, MIME/format, grayscale/RGBA, metadata invalid, dan CORS.
- `browser_tests.json`: 6 tes Chrome headless lulus di desktop 1440px dan mobile 390px; mencakup upload, seluruh mode model, riwayat/reset, invalid file, drag-and-drop, dan halaman penelitian.
- `layout_checks.json`: tujuh ukuran layar, tanpa overflow horizontal dan kegagalan kontras teks halaman awal; skip link dan reduced motion lulus.
- Backend benar-benar dihentikan untuk memeriksa tampilan unavailable; screenshot `backend-unavailable.png` merekam pesan koneksi. Backend lalu dijalankan kembali melalui `run_local.py`.
- Build `npm run build` berhasil. Pengujian browser memakai server lokal sebenarnya, tanpa response prediksi mock.

## Bukti visual

- Input: `../screenshots/desktop-input.png` dan `mobile-input.png`.
- Proses nyata: `../screenshots/processing-full.png`.
- Output: `../screenshots/desktop-vit-output.png`, `desktop-compare-output.png` dan versi mobile.
- Invalid: `../screenshots/desktop-invalid.png` dan `mobile-invalid.png`.
- Video tanpa audio, 2 menit 14 detik: `../video/video_demo.mp4`.

## Batas pengujian

Belum menguji CUDA, pembaca layar, atau perangkat mobile fisik. Aplikasi lokal tidak memakai hosting atau database. Hasil adalah skor keluaran model penelitian, bukan diagnosis atau probabilitas klinis terkalibrasi.
