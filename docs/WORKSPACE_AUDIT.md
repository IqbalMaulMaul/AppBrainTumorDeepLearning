# Audit workspace

## Pembaruan setelah berkas dilengkapi — 30 Desember 2026

Kedua checkpoint asli telah tersedia dan berhasil dimuat secara strict. Metadata sesuai notebook: ukuran 224, mean/std [0.5, 0.5, 0.5], empat kelas berurutan, dan frozen encoder ViT. Ukuran checkpoint CNN 4.723.941 byte, ViT 343.291.421 byte. Dua input tersedia: `assets/demo_images/sample_glioma.jpg` dan `sample_pituitary.jpg`.

Backend dan frontend lokal telah diimplementasikan. 20 tes backend dan 6 tes browser lulus; empat perbandingan terhadap fungsi notebook pada CPU memiliki selisih skor maksimum 0.0. Screenshot dan video demo 2 menit 14 detik tersedia di `evidence/`. Detail aktual: `evidence/test_results/FUNCTIONAL_TESTS.md`. Instruksi terakhir pemilik menetapkan lokal saja, sehingga Vercel/Supabase tidak digunakan.

## Catatan audit awal (sebelum berkas dilengkapi)

Tanggal: 30 Desember 2026 (Asia/Jakarta).

## Status

Ekstraksi dan Phase 1 audit selesai. Implementasi belum dimulai karena dua checkpoint asli belum tersedia. `docs/INITIAL_FILES_CHECKLIST.md` bagian D mensyaratkan kedua checkpoint tersedia sebelum implementasi. `AGENT_GUIDE.md` mewajibkan meminta checkpoint kepada pemilik jika belum tersedia dan melarang UI final sebelum inferensi asli berhasil.

## Pemeriksaan yang telah dilakukan

| Komponen | Hasil pemeriksaan |
|---|---|
| Arsip starter | 36 file diekstrak; semua byte file hasil ekstraksi identik dengan isi ZIP. |
| Dokumen Markdown root | Keenam dokumen identik dengan salinan di starter; tidak ada konflik instruksi. |
| Dokumen proyek | AGENT_GUIDE, README, PRD, SDD, RESEARCH_BASELINE, INITIAL_FILES_CHECKLIST, PROJECT_STRUCTURE, SUBMISSION_MAPPING, dan README subfolder sudah dibaca. |
| Notebook | Tersedia, JSON dapat dibaca, 41 sel termasuk 21 sel kode; tidak ada output error tersimpan. Source kode ditinjau, notebook tidak dijalankan ulang. |
| Hasil eksperimen | Metadata, label mapping, laporan klasifikasi, perbandingan model, riwayat training, dan lima grafik tersedia. |
| Checkpoint ViT | `backend/models/pretrained_vit_brain_mri.pth` belum tersedia. |
| Checkpoint CNN | `backend/models/custom_cnn_brain_mri.pth` belum tersedia. |
| Sampel MRI | Tidak ada JPG/JPEG/PNG di `assets/demo_images/`; hanya README. Grafik evaluasi bukan sampel MRI pengujian. |
| Backend/frontend | Masih starter, belum aplikasi yang dapat dijalankan. |
| Kredensial Kaggle | Tidak ditemukan file bernama `kaggle.json` di workspace; bukan audit menyeluruh terhadap semua kemungkinan secret. |

SHA-256 ZIP sumber: `ab8fe1b1317926a3b0c916fbb074e0fc4b26a0dc29193fd93c72fb29e67088ce`.

## Kontrak penelitian yang dikonfirmasi

- Platform: aplikasi web lokal, FastAPI/PyTorch/Transformers dan React/Vite/TypeScript/Tailwind.
- Urutan kelas: `glioma`, `meningioma`, `notumor`, `pituitary`.
- CustomCNN: empat ConvBlock 3→32→64→128→256, adaptive average pool, flatten, dropout 0.40, Linear(256, 4). Detail nama layer dan dropout mengikuti notebook.
- ViT: `google/vit-base-patch16-224-in21k`, empat label, encoder dibekukan (`vit_unfreeze_last_n = 0`).
- Preprocessing evaluasi: RGB, Resize(224,224), ToTensor, Normalize menggunakan mean/std checkpoint; tanpa augmentasi.
- Notebook memakai autocast float16 saat inferensi CUDA dan softmax pada logits float32. Mode presisi dan device harus dicatat saat uji konsistensi; toleransi numerik belum dapat ditentukan.
- Sel ekspor notebook menyimpan checkpoint lengkap dengan `state_dict` dan metadata; file `*_best_state_dict.pth` saja tidak memenuhi kontrak checkpoint lengkap.
- CSV dan metadata mencatat akurasi test CNN 0.7102272727272727 dan ViT 0.8377525252525253. Angka ini merupakan hasil penelitian tersimpan, bukan hasil pengujian aplikasi lokal.

## Berkas yang perlu dilengkapi pemilik

1. Salin `pretrained_vit_brain_mri.pth` dan `custom_cnn_brain_mri.pth` dari backup penelitian ke `backend/models/` di folder starter ini, atau berikan lokasi lokal kedua file agar dapat disalin.
2. Sediakan minimal dua gambar MRI 2D berbeda, legal dan tanpa identitas pasien, di `assets/demo_images/`. File invalid untuk skenario penolakan dapat dibuat saat implementasi tes.

## Kelanjutan setelah prasyarat tersedia

1. Validasi checkpoint, metadata, mapping kelas, dan kecocokan state dictionary dengan arsitektur notebook.
2. Implementasikan backend, pemuatan model sekali saat startup, validasi upload, dan endpoint health/models/predict/compare.
3. Uji inferensi kedua checkpoint pada dua gambar berbeda dan penolakan input invalid. Bandingkan dengan fungsi notebook pada input dan checkpoint yang sama; catat selisih aktual.
4. Bangun frontend setelah inferensi asli berhasil, lalu jalankan pengujian lokal dan siapkan bukti, dokumentasi, serta berkas pengumpulan.

Belum ada hasil inferensi, pengujian API, screenshot aplikasi, atau video demo yang dapat dilaporkan. Checkpoint tidak dibuat ulang atau diganti model generik.
