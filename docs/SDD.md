# SOFTWARE DESIGN DOCUMENT (SDD)

## 1. Ringkasan Desain

MVP menggunakan **React + Vite + TypeScript + Tailwind CSS** sebagai web frontend dan **FastAPI + PyTorch** sebagai inference backend. Pengguna membuka aplikasi melalui browser. Frontend mengirim gambar melalui REST API `multipart/form-data`; backend memvalidasi, melakukan preprocessing yang sama dengan notebook, lalu menjalankan checkpoint CNN dan/atau ViT.

```text
Browser (React / Vite / TypeScript / Tailwind)
  ├─ Upload / Drag & Drop
  ├─ Image Preview
  ├─ Model Selector (ViT / CNN / Compare)
  ├─ Prediction Result + 4 Scores
  └─ Session History (client memory)
             │ HTTP multipart / JSON
             ▼
FastAPI Backend
  ├─ CORS + Request Validation
  ├─ Image Decoder / RGB Conversion
  ├─ Shared Inference Preprocessing
  ├─ Model Registry (load once at startup)
  ├─ CNN Inference Service
  └─ ViT Inference Service
       │                 │
       ▼                 ▼
  Custom CNN .pth     Pretrained ViT .pth
```

Deployment pengumpulan dapat berjalan lokal. Tidak ada persyaratan APK maupun hosting publik.

## 2. Struktur Direktori Workspace

```text
BrainTumorAI/
├── AGENT_GUIDE.md
├── README.md
├── .gitignore
│
├── docs/
│   ├── PRD.md
│   ├── SDD.md
│   ├── RESEARCH_BASELINE.md
│   ├── INITIAL_FILES_CHECKLIST.md
│   └── SUBMISSION_MAPPING.md
│
├── research/
│   ├── notebook/
│   │   └── ProjectAkhir_DL_BrainTumor_CNN_vs_ViT.ipynb
│   └── experiment_results/
│       ├── experiment_metadata.json
│       ├── label_mapping.json
│       ├── model_comparison.csv
│       ├── classification_report_custom_cnn.csv
│       ├── classification_report_pretrained_vit.csv
│       ├── training_history_custom_cnn.csv
│       ├── training_history_pretrained_vit.csv
│       └── charts/
│
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.ts
│   ├── tsconfig.json
│   ├── .env.example
│   ├── public/
│   └── src/
│       ├── main.tsx
│       ├── App.tsx
│       ├── components/
│       ├── pages/
│       ├── services/
│       ├── types/
│       └── styles/
│
├── backend/
│   ├── requirements.txt
│   ├── .env.example
│   ├── app/
│   │   ├── main.py
│   │   ├── api/routes/
│   │   ├── core/
│   │   ├── ml/
│   │   ├── schemas/
│   │   └── services/
│   ├── models/
│   │   ├── pretrained_vit_brain_mri.pth   # user supplies
│   │   └── custom_cnn_brain_mri.pth        # user supplies
│   └── tests/
│
├── assets/
│   └── demo_images/                       # legal sample images only
│
└── evidence/
    ├── screenshots/
    ├── test_results/
    └── video/
```

The complete public dataset is not copied into the web client. For final course submission, follow `docs/SUBMISSION_MAPPING.md` and provide the dataset or its official source/access instructions in the required `dataset/` folder.

## 3. Technology Stack

### Frontend

- React with TypeScript.
- Vite as development/build tool.
- Tailwind CSS for responsive UI.
- Native Fetch API or Axios for HTTP requests.
- Chart component (e.g. Recharts) for four-class score visualization; do not use chart values except those returned by API.

### Backend

- Python 3.10+ (use the version compatible with installed PyTorch/Transformers).
- FastAPI and Uvicorn.
- PyTorch and Transformers.
- torchvision and Pillow for image preprocessing.
- python-multipart for upload handling.
- pytest and FastAPI TestClient/httpx for tests.

Exact dependency versions must be recorded in the final requirements/lock files after successful local installation. Do not silently upgrade libraries if checkpoint loading breaks.

## 4. Model Specifications

### 4.1 Shared class mapping

| Index | Internal label | Display label |
|---:|---|---|
| 0 | `glioma` | Glioma |
| 1 | `meningioma` | Meningioma |
| 2 | `notumor` | No Tumor |
| 3 | `pituitary` | Pituitary |

Use the same order in checkpoint, preprocessing output, API response, and frontend display.

### 4.2 Custom CNN

Recreate the notebook architecture exactly:

- `ConvBlock(3, 32, dropout=0.05)`
- `ConvBlock(32, 64, dropout=0.10)`
- `ConvBlock(64, 128, dropout=0.15)`
- `ConvBlock(128, 256, dropout=0.20)`
- Each `ConvBlock`: Conv2d 3×3 padding 1 no bias → BatchNorm2d → ReLU → Conv2d 3×3 padding 1 no bias → BatchNorm2d → ReLU → MaxPool2d(2) → Dropout2d (or Identity when zero).
- AdaptiveAvgPool2d(1,1) → Flatten → Dropout(0.40) → Linear(256, 4).

Expected total parameters from experiment: 1,174,244. Use this as a diagnostic, not as a replacement for strict state-dict loading.

### 4.3 Pretrained ViT

- Base: `google/vit-base-patch16-224-in21k`.
- Classifier output: 4 labels.
- Encoder frozen in the recorded experiment (`vit_unfreeze_last_n = 0`); classifier head trained.
- Recorded total parameters: 85,801,732; trainable parameters: 3,076.
- Instantiate the matching Hugging Face ViT architecture/configuration, then load the complete `state_dict` from `pretrained_vit_brain_mri.pth` strictly. A warning during initial construction about a mismatched pretrained classification head may be expected, but final state-dict loading must succeed; no missing/unexpected keys should remain after strict loading.

### 4.4 Checkpoint contract

Expected files in `backend/models/`:

- `pretrained_vit_brain_mri.pth`
- `custom_cnn_brain_mri.pth`

Each full checkpoint is a dictionary containing at least:

- `model_name`
- `state_dict`
- `class_names`
- `label2id`
- `image_size`
- `image_mean`
- `image_std`
- `seed`
- ViT checkpoint also contains `vit_unfreeze_last_n`.

Validate these keys, the class mapping, and tensor compatibility on startup. Load only files supplied by the project owner. Because `.pth` files use PyTorch serialization, do not load untrusted files.

## 5. Preprocessing Contract

For every model, follow the evaluation/inference transform from the notebook:

1. Decode uploaded image with Pillow.
2. Convert to RGB.
3. Resize to `(224, 224)` using torchvision `Resize` default interpolation behavior as in notebook.
4. Convert to tensor (`ToTensor`).
5. Normalize with checkpoint `image_mean` and `image_std`.
6. Add batch dimension and transfer tensor to selected device.

Do not apply training-only `RandomHorizontalFlip(p=0.5)` at inference. Do not create separate CNN preprocessing unless the notebook/checkpoint shows it differs; the recorded experiment uses the shared evaluation transform.

Regression tests must use the exact same image in notebook and API. Record top-class agreement and measured numeric score difference.

## 6. Backend Design

### 6.1 Suggested modules

- `app/main.py`: FastAPI application, lifespan startup/shutdown, router registration.
- `app/core/config.py`: environment configuration and paths.
- `app/core/model_registry.py`: load/check both checkpoints once and expose readiness.
- `app/ml/custom_cnn.py`: exact CNN and ConvBlock implementation.
- `app/ml/model_loader.py`: construct/load ViT and CNN state dictionaries.
- `app/ml/preprocessing.py`: shared deterministic transform.
- `app/services/inference_service.py`: inference, softmax, label mapping, timing.
- `app/api/routes/health.py`: health/readiness endpoint.
- `app/api/routes/models.py`: model metadata endpoint.
- `app/api/routes/predictions.py`: predict and compare endpoints.
- `app/schemas/prediction.py`: Pydantic response models.

The names can be changed if separation of concerns is maintained.

### 6.2 API Contract

Base prefix: `/api/v1`.

#### `GET /api/v1/health`

Purpose: report backend status and model readiness.

Example response:

```json
{
  "status": "ok",
  "models": {
    "vit": {"loaded": true},
    "cnn": {"loaded": true}
  },
  "device": "cpu"
}
```

The response must reflect actual load state. Do not return loaded=true if a checkpoint failed.

#### `GET /api/v1/models`

Return model ids, display names, readiness, class labels, image size, and which model is designated primary. Do not expose local absolute paths.

#### `POST /api/v1/predict`

Content type: `multipart/form-data`.

Fields:
- `image`: required file.
- `model`: required enum `vit` or `cnn`.

Example response:

```json
{
  "model": "vit",
  "predicted_class": "meningioma",
  "display_label": "Meningioma",
  "scores": [
    {"class": "glioma", "label": "Glioma", "score": 0.12},
    {"class": "meningioma", "label": "Meningioma", "score": 0.70},
    {"class": "notumor", "label": "No Tumor", "score": 0.08},
    {"class": "pituitary", "label": "Pituitary", "score": 0.10}
  ],
  "inference_ms": 32.1
}
```

The values above are schema examples only, **not actual predictions**. The API must fill them from real model inference.

#### `POST /api/v1/compare`

Content type: `multipart/form-data`.

Field:
- `image`: required file.

Return two independent prediction objects: `vit` and `cnn`, each following the predict response schema. Both must process the exact same decoded image and preprocessing transform.

### 6.3 Error Handling

- 400: invalid or corrupted image.
- 413: image exceeds upload limit.
- 415: unsupported media/image format.
- 422: missing or unsupported model selector / invalid request fields.
- 503: requested model is not loaded or backend model is unavailable.
- 500: unexpected inference error; return a generic user-safe message and log technical traceback server-side without image bytes or sensitive metadata.

### 6.4 Runtime and privacy

- Select CUDA if available; otherwise CPU.
- Load both models once during FastAPI lifespan startup.
- Set models to `.eval()` and wrap inference in `torch.inference_mode()`.
- Never save input image to persistent disk. Prefer in-memory decoding; delete temporary files in `finally` if unavoidable.
- Configure CORS for local frontend origin(s) only, e.g. Vite dev origin; avoid wildcard in final configuration unless the local demo requires it and the reason is documented.
- Default max upload: 10 MB, configurable via environment variable.

## 7. Frontend Design

### 7.1 Pages/sections

A single-page application is sufficient for MVP:

1. **Header / intro:** product name, compact description, clear non-clinical disclaimer.
2. **Upload panel:** file picker and drag/drop; allowed formats and size hint.
3. **Image preview:** preview plus remove/replace action.
4. **Model selector:** ViT (default), CNN, Compare.
5. **Analyze action:** disabled until valid image and API availability.
6. **Results:** predicted class, model, inference time, four score bars/chart.
7. **Compare view:** CNN and ViT outputs side-by-side.
8. **Session history:** timestamp/model/class only; do not store image binary or patient metadata.
9. **Footer/about:** research prototype disclaimer.

### 7.2 Suggested component structure

- `App.tsx`
- `components/AppHeader.tsx`
- `components/UploadCard.tsx`
- `components/ImagePreview.tsx`
- `components/ModelSelector.tsx`
- `components/PredictionResult.tsx`
- `components/ScoreChart.tsx`
- `components/CompareResults.tsx`
- `components/SessionHistory.tsx`
- `components/Disclaimer.tsx`
- `services/api.ts`
- `types/api.ts`

### 7.3 UI states

- Idle/no image.
- Image selected/preview ready.
- Upload validation error.
- Analyzing/loading.
- Prediction success.
- Compare success.
- API unavailable/model unavailable.
- Inference error.

Do not show invented percentages while loading or when API call fails.

## 8. Frontend Configuration

Use a Vite environment variable, e.g.:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

The frontend must not contain checkpoint bytes or secrets. For a local demo on the same computer, browser accesses Vite and FastAPI through localhost. If testing on another device, configure the backend host/network address and CORS explicitly; public hosting is not required.

## 9. Testing Strategy

### Backend automated tests

- Health endpoint correctly reports model readiness.
- Models endpoint returns four labels in the correct order.
- Unsupported file returns expected error.
- Corrupt image returns expected error.
- Oversized upload returns 413.
- Unknown model mode returns 422.
- Valid image with ViT returns four scores summing approximately to 1.
- Valid image with CNN returns four scores summing approximately to 1.
- Compare mode returns both outputs for same image.

### Required functional evidence from course

| Test | Input | Expected |
|---|---|---|
| F-01 | Valid MRI image A (JPG/PNG) | Real inference response with four scores. |
| F-02 | Different valid MRI image B | Second real inference response. |
| F-03 | Invalid file (TXT/corrupted/unsupported) | Request rejected with clear message; UI remains usable. |

Record expected output, actual output, status/pass, test date, and screenshot in `evidence/test_results/`.

### Notebook consistency test

Use one or more images that can be run through the notebook's test transform. Compare predictions from notebook and backend with the same checkpoint. Top predicted class should agree in the same environment; document any small numeric difference with an observed tolerance.

## 10. Local Run and Build

### Backend (suggested commands)

```bash
cd backend
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

### Frontend (suggested commands)

```bash
cd frontend
npm install
npm run dev
```

The agent must create working `requirements.txt`, `package.json`, `.env.example`, and setup instructions. Confirm actual commands and ports in README after implementation.

## 11. Course Submission Mapping

The teacher's required archive is `NIM_Nama_ProjectAkhir_DL.zip`, containing:

- `dataset/` with legal data or official source/access instructions and README.
- `notebook/ProjectAkhir_DL.ipynb`.
- `artikel/Artikel_JICHI.pdf` and `artikel/source/` containing `.tex`, `.bib`, figures, class/style.
- `aplikasi/` containing frontend and backend source, model/checkpoint or accessible model link, dependencies, README, test evidence, screenshots, and demo video.
- Root `README.txt`.

See `docs/SUBMISSION_MAPPING.md` for exact mapping. No APK is specified by the assignment.
