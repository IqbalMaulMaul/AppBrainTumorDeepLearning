# Research Baseline — Acuan Implementasi Web

Sumber: notebook hasil eksperimen dan `outputs_audit.zip` yang diperiksa pada 30 Desember 2026. Angka merupakan hasil eksperimen tercatat, bukan klaim validasi klinis.

## Dataset dan split

- Dataset slug: `masoudnickparvar/brain-tumor-mri-dataset`.
- Empat kelas dan urutan label: `glioma` (0), `meningioma` (1), `notumor` (2), `pituitary` (3).
- Citra training setelah cleaning: 5.429.
- Citra testing setelah cleaning: 1.584.
- Train setelah stratified split 80:20: 4.343.
- Validation: 1.086.
- Test: 1.584.
- File gambar rusak tercatat: 0 pada training dan 0 pada testing.
- Hash identik lintas split yang tercatat: 0.
- Split tidak dikelompokkan berdasarkan pasien; kemungkinan overlap per pasien belum dapat disingkirkan.

## Pengaturan eksperimen

- Seed: metadata utama 42; notebook mereset seed `SEED + 1` sebelum inisialisasi/training ViT.
- Image size: 224 × 224 RGB.
- Batch size: 16.
- Maksimum epoch: 8.
- Early stopping patience: 3.
- Loss: weighted Cross Entropy, bobot kelas dihitung dari training split.
- Optimizer: AdamW.
- CNN learning rate: 1e-3; weight decay 1e-4.
- ViT classifier head learning rate: 1e-3; weight decay 0.01.
- `VIT_UNFREEZE_LAST_N = 0`: encoder dibekukan dan classification head dilatih.
- Augmentasi training: horizontal flip p=0.5 hanya untuk training.
- Evaluation/inference: RGB → Resize(224,224) → ToTensor → Normalize menggunakan mean/std dari `ViTImageProcessor` yang disimpan di checkpoint.

## Hasil test

| Model | Test loss | Accuracy | Macro precision | Macro recall | Macro F1 | Best epoch | Training time |
|---|---:|---:|---:|---:|---:|---:|---:|
| Custom CNN | 0.8985 | 0.7102 | 0.7084 | 0.7083 | 0.6980 | 3 | 170.26 s |
| Pretrained ViT | 0.4727 | 0.8378 | 0.8379 | 0.8366 | 0.8336 | 8 | 217.69 s |

## ViT per-class report

| Kelas | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| glioma | 0.8746 | 0.7228 | 0.7915 | 386 |
| meningioma | 0.7668 | 0.7186 | 0.7419 | 398 |
| notumor | 0.8404 | 0.9875 | 0.9080 | 400 |
| pituitary | 0.8697 | 0.9175 | 0.8929 | 400 |

## Parameter counts

- Custom CNN total/trainable: 1,174,244 / 1,174,244.
- ViT total/trainable: 85,801,732 / 3,076.

## Checkpoint files

- `custom_cnn_brain_mri.pth` — complete CNN checkpoint.
- `pretrained_vit_brain_mri.pth` — complete ViT checkpoint.

Both checkpoints were loaded again from backup and returned the same test accuracy as in the notebook runtime: CNN 0.710227..., ViT 0.837752....

## Implementation constraints

- ViT is the default/primary model in the web demo because its test metrics are higher in the recorded experiment.
- CNN remains available as the baseline and comparison model.
- Match the notebook's exact `CustomCNN`, class order, image size, image mean, image std, and inference transform.
- Do not call the output a diagnosis. Scores are model outputs, not calibrated clinical probabilities.
- This is one recorded seed/configuration. Do not claim statistical significance or universal superiority.
