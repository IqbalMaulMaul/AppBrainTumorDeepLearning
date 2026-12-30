# Checklist Berkas Awal — Web Edition

## A. Wajib dimasukkan oleh pemilik proyek

| File/folder | Lokasi | Status |
|---|---|---|
| Checkpoint lengkap ViT | `backend/models/pretrained_vit_brain_mri.pth` | Tersedia dan berhasil dimuat strict |
| Checkpoint lengkap CNN | `backend/models/custom_cnn_brain_mri.pth` | Tersedia dan berhasil dimuat strict |
| Notebook eksperimen | `research/notebook/ProjectAkhir_DL_BrainTumor_CNN_vs_ViT.ipynb` | Sudah ada |
| Output evaluasi/metadata | `research/experiment_results/` | Sudah ada |
| Dokumen PRD/SDD | `docs/` | Sudah ada |

## B. Tidak perlu dimasukkan ke workspace aplikasi

- `kaggle.json` atau Kaggle API token.
- Dataset training lengkap di folder frontend.
- ZIP audit besar jika file hasil yang sudah diekstrak tersedia.
- File Android/Gradle/APK — platform yang dipilih untuk tugas ini adalah web.

## C. Sampel untuk tes aplikasi

Siapkan dua gambar MRI 2D berbeda yang legal untuk pengujian dan satu file invalid (mis. `.txt` atau gambar rusak). Simpan di `assets/demo_images/` atau lokasi tes yang tidak dipublikasikan. Jangan memakai gambar yang memuat identitas pasien.

## D. Sebelum agent mulai implementasi

- [x] Kedua checkpoint ada di `backend/models/`.
- [x] Ukuran kedua file tidak nol dan file dapat dibaca dengan `torch.load`.
- [x] Nama checkpoint persis seperti yang didokumentasikan.
- [x] Agent sudah membaca `AGENT_GUIDE.md`, PRD, SDD, dan research baseline.
- [x] Tidak ditemukan file `kaggle.json` pada audit workspace; bukan pemindaian semua kemungkinan secret.

## E. Yang harus dibuat oleh Antigravity

- [x] Backend FastAPI dan model loader CNN/ViT.
- [x] Test loading checkpoint dan real inference.
- [x] REST API health, models, predict, compare.
- [x] Frontend React/Vite/Tailwind.
- [x] Validasi input, error/loading states, chart hasil.
- [x] README, konfigurasi environment, dependency files.
- [x] Tiga uji fungsional dan bukti konsistensi dengan notebook.
- [x] Screenshot input/proses/output dan video demo 2–3 menit.

**Catatan:** jangan membangun UI final sebelum backend berhasil menjalankan inferensi asli.
