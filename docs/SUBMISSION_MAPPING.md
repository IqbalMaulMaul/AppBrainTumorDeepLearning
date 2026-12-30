# Pemetaan Workspace ke Format Pengumpulan Dosen

Dosen meminta satu arsip bernama `NIM_Nama_ProjectAkhir_DL.zip`. Struktur final pengumpulan harus mengikuti struktur resmi di bawah ini. Workspace Antigravity adalah tempat kerja; jangan langsung mengumpulkan workspace tanpa memetakan hasil ke format dosen.

```text
NIM_Nama_ProjectAkhir_DL/
├── dataset/
│   ├── README.txt
│   └── [dataset legal atau tautan resmi + petunjuk akses]
│
├── notebook/
│   └── ProjectAkhir_DL.ipynb
│
├── artikel/
│   ├── Artikel_JICHI.pdf
│   └── source/
│       ├── main.tex
│       ├── references.bib
│       ├── figures/
│       └── [file class/style resmi JICHI]
│
├── aplikasi/
│   ├── frontend/
│   ├── backend/
│   ├── models/ atau MODEL_LINK.txt
│   ├── README.txt
│   ├── test-evidence/
│   ├── screenshots/
│   └── video_demo.mp4
│
└── README.txt
```

## Pemetaan dari workspace

| Workspace Antigravity | Tujuan pengumpulan |
|---|---|
| `research/notebook/ProjectAkhir_DL_BrainTumor_CNN_vs_ViT.ipynb` | `notebook/ProjectAkhir_DL.ipynb` |
| Dataset asli atau README akses resmi | `dataset/` |
| Source dan PDF artikel JICHI | `artikel/` dan `artikel/source/` |
| `frontend/` | `aplikasi/frontend/` |
| `backend/` | `aplikasi/backend/` |
| `backend/models/*.pth` atau tautan yang dapat diakses dosen | `aplikasi/models/` atau `aplikasi/MODEL_LINK.txt` |
| `evidence/test_results/` | `aplikasi/test-evidence/` |
| `evidence/screenshots/` | `aplikasi/screenshots/` |
| `evidence/video/` | `aplikasi/video_demo.mp4` |
| `README.md` | `README.txt` di root (sesuaikan isi dan nama) |

## Dataset

Jika lisensi dan ukuran mengizinkan distribusi, sertakan dataset sesuai ketentuan. Jika distribusi tidak diperbolehkan, `dataset/README.txt` harus berisi sumber resmi, lisensi, deskripsi kelas, cara memperoleh, dan instruksi akses yang dapat diperiksa dosen. Jangan sertakan kredensial Kaggle.

## Model checkpoint

Dosen meminta source code aplikasi, checkpoint atau tautan model, dependensi, README, bukti pengujian, screenshot, dan video demo. Jika `.pth` terlalu besar untuk arsip, sediakan tautan Google Drive dengan izin akses dosen dan tulis lokasinya dalam `MODEL_LINK.txt`; uji tautan dari akun/perangkat lain sebelum dikumpulkan. Pastikan tidak ada token pribadi di tautan atau folder.

## Catatan platform

Ketentuan dosen menyebut aplikasi **web atau mobile**. Proyek ini memilih web. Dengan demikian, `aplikasi/frontend/` + `aplikasi/backend/` adalah deliverable aplikasi; APK tidak diwajibkan.
