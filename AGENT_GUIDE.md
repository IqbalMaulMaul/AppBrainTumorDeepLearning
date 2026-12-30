# Instruksi untuk AI Agent Antigravity — BrainTumor AI Web

## Peran dan tujuan

Bertindak sebagai lead full-stack developer untuk membangun **aplikasi web** prototipe klasifikasi citra Brain Tumor MRI. Gunakan hasil penelitian dan checkpoint asli. **Jangan membuat aplikasi Android/APK**; platform proyek yang dipilih adalah web.

## Wajib dibaca sebelum coding

1. `docs/PRD.md`
2. `docs/SDD.md`
3. `docs/RESEARCH_BASELINE.md`
4. `docs/INITIAL_FILES_CHECKLIST.md`
5. `docs/SUBMISSION_MAPPING.md`
6. `research/notebook/ProjectAkhir_DL_BrainTumor_CNN_vs_ViT.ipynb`

## Integritas eksperimen — wajib

- Gunakan checkpoint asli dari `backend/models/`:
  - `pretrained_vit_brain_mri.pth`
  - `custom_cnn_brain_mri.pth`
- Jika checkpoint belum tersedia, minta pemilik proyek menyalinnya. Jangan membuat file dummy atau mengganti model dengan model pretrained generik.
- Dilarang menggunakan prediksi acak, hard-coded, mock, atau response statis.
- Pertahankan urutan kelas: `glioma`, `meningioma`, `notumor`, `pituitary`.
- Gunakan arsitektur CustomCNN persis seperti notebook. Jangan mendesain ulang layer.
- ViT: `google/vit-base-patch16-224-in21k`, 4 label; eksperimen menggunakan frozen encoder (`vit_unfreeze_last_n = 0`) dan melatih classification head.
- Checkpoint lengkap berupa dictionary yang memiliki `state_dict`, `class_names`, `label2id`, `image_size`, `image_mean`, `image_std`, dan metadata terkait. Implementasikan loader yang memvalidasi struktur ini sebelum menandai model siap.
- Preprocessing inference harus sama dengan transform evaluasi notebook: buka gambar → RGB → Resize(224, 224) → ToTensor → Normalize dengan `image_mean` dan `image_std` dari checkpoint. Jangan memakai augmentasi horizontal flip saat inferensi.
- Ambil label dan normalisasi dari metadata checkpoint/riset; jangan mengasumsikan label mapping yang berbeda.
- Output softmax harus disebut **skor/probabilitas keluaran model**, bukan kepastian diagnosis klinis atau probabilitas klinis terkalibrasi.

## Urutan implementasi — jangan lompat tahap

### Phase 1 — Audit workspace

- Periksa semua dokumen.
- Periksa dua checkpoint ada dan ukuran file masuk akal.
- Periksa notebook dan hasil eksperimen tersedia.
- Laporkan file yang belum tersedia; jangan membuat asumsi palsu.

### Phase 2 — Backend terlebih dahulu

- Buat FastAPI app, konfigurasi CORS lokal, validasi upload, model registry, preprocessing, inference service, dan endpoint health/models/predict/compare.
- Load model satu kali ketika startup/lifespan, bukan pada setiap request.
- Pilih device otomatis CPU/CUDA; sediakan fallback CPU.
- Terapkan batas file upload dan validasi decoder gambar.
- Tidak menyimpan gambar upload permanen.
- Tambahkan automated tests. Backend harus diuji dengan file checkpoint asli.

### Phase 3 — Uji konsistensi model

- Gunakan minimal dua gambar uji valid berbeda.
- Cocokkan keluaran backend dengan notebook untuk gambar yang sama dan checkpoint yang sama.
- Bandingkan kelas prediksi dan selisih skor numerik. Catat toleransi yang benar-benar terukur; jangan menciptakan toleransi tanpa bukti.
- Uji satu file invalid.
- Jangan lanjut ke UI final jika inference belum berhasil.

### Phase 4 — Frontend web

- Bangun UI React + Vite + TypeScript + Tailwind CSS.
- Buat upload/drag-and-drop, preview, pemilih mode ViT/CNN/Compare, loading/error states, hasil prediksi, empat skor kelas, dan session history.
- Gunakan API service terpisah dan base URL dari environment variable.
- Pastikan responsive untuk desktop dan mobile browser.

### Phase 5 — Final test dan dokumentasi

- Jalankan backend dan frontend lokal.
- Luluskan minimal dua input valid berbeda dan satu input invalid.
- Simpan screenshot input, proses, dan output.
- Buat video demo 2–3 menit.
- Lengkapi README setup dan README aplikasi.
- Siapkan folder `aplikasi/` untuk berkas pengumpulan dosen.

## Batasan produk dan keselamatan

- Jangan menyebut hasil sebagai diagnosis atau rekomendasi pengobatan.
- Tampilkan disclaimer yang terlihat: “Prototipe akademik untuk klasifikasi citra pada dataset penelitian; bukan alat diagnosis klinis.”
- Jangan menyimpan gambar MRI pengguna secara permanen. Hapus file temporary setelah request.
- Jangan meminta atau menyimpan API key Kaggle di source aplikasi.
- Jangan memasukkan dataset training penuh ke frontend.
- Jangan menambahkan login, database cloud, DICOM/NIfTI, segmentasi, atau hosting publik kecuali diminta.

## Definition of Done

- Backend memuat kedua checkpoint asli dan melaporkan readiness yang akurat.
- API menghasilkan hasil inferensi aktual dari gambar yang diunggah.
- Frontend React bisa mengunggah gambar, memilih model, dan menampilkan hasil.
- Compare mengembalikan hasil CNN dan ViT dari gambar sama.
- Minimal tiga skenario uji terdokumentasi: dua valid berbeda dan satu invalid.
- Hasil backend pada sampel yang sama konsisten dengan notebook dalam toleransi terukur.
- README menjelaskan instalasi, menjalankan backend/frontend, konfigurasi API, dan pengujian.
- Screenshot dan video demo 2–3 menit tersedia.
- Tidak ada klaim klinis atau hasil dummy.
