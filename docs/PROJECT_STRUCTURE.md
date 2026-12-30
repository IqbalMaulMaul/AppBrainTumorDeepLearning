# Struktur Folder BrainTumorAI Web

```text
BrainTumorAI/
├── AGENT_GUIDE.md
├── README.md
├── docs/ (PRD, SDD, baseline, checklist, submission mapping)
├── research/
│   ├── notebook/ProjectAkhir_DL_BrainTumor_CNN_vs_ViT.ipynb
│   └── experiment_results/ (CSV, JSON, charts)
├── frontend/ (React + Vite + TypeScript + Tailwind)
├── backend/
│   ├── app/ (FastAPI routes, ML, services, schemas, config)
│   ├── models/ (two original .pth checkpoints supplied by owner)
│   └── tests/
├── assets/demo_images/ (legal test samples only)
└── evidence/ (screenshots, test results, demo video)
```

This is the development workspace. For LMS submission, map files into the lecturer's required `dataset/`, `notebook/`, `artikel/`, and `aplikasi/` structure as described in `docs/SUBMISSION_MAPPING.md`.
