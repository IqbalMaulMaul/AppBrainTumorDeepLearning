# Article evidence matrix

Audit date: **30 December 2026, Asia/Jakarta**. Scope: evidence audit only; no manuscript drafted, experiments rerun, models retrained, or experimental files changed.

Requested title: **Comparative Evaluation of Custom Convolutional Neural Network and Pretrained Vision Transformer for Brain Tumor MRI Classification.**

Paths below are relative to the project root. Notebook cell numbers are **zero-based JSON indices**, followed by the saved execution count where useful. This convention avoids confusing notebook section numbers with executable cells.

## 1. Evidence status and limits

- **V — verified artifact:** source, saved output, CSV, chart, or checkpoint metadata inspected and mutually checked where available. This verifies the supplied record, not an independent reproduction of full-dataset performance.
- **D — derived:** arithmetic from verified artifacts; not a new experiment or an originally exported metric.
- **L — limited:** evidence exists, but its scope cannot support a broader claim.
- **M — missing/unresolved:** required evidence or a decision is absent.
- **P — proposed:** a possible future experiment or analysis; never a completed result.

The evidence supports a descriptive, single-configuration comparison on one public image dataset. It does not establish clinical diagnostic validity, patient-independent generalization, causal superiority of attention over convolution, or statistical significance.

## 2. Artifact inventory

| Artifact | Inspection and status | Manuscript role |
|---|---|---|
| `AGENT_GUIDE.md`, `docs/PRD.md`, `docs/SDD.md`, `docs/RESEARCH_BASELINE.md` | V: read; experimental integrity and nonclinical boundaries retained. | Project constraints; corroborating summaries, not independent experimental observations. |
| `research/notebook/ProjectAkhir_DL_BrainTumor_CNN_vs_ViT.ipynb` | V: all 41 cells read, including 21 code cells and saved tables/text; figures inspected. | Primary protocol and saved execution record. |
| `research/experiment_results/model_comparison.csv` | V: two model rows, full-precision test metrics, timing and parameter counts. | Main aggregate results table. |
| `research/experiment_results/perbandingan_model_test.csv` | V: byte-identical to `model_comparison.csv`; same SHA-256. | Duplicate export; not a second experiment or replication. |
| `research/experiment_results/classification_report_custom_cnn.csv` | V: all class and aggregate rows inspected; class metrics reconciled with confusion-matrix counts. | CNN class-level results. |
| `research/experiment_results/classification_report_pretrained_vit.csv` | V: same checks as CNN. | ViT class-level results. |
| `research/experiment_results/training_history_custom_cnn.csv` | V: six completed epochs; validation-selected epoch 3. | Learning dynamics and stopping behavior. |
| `research/experiment_results/training_history_pretrained_vit.csv` | V: eight completed epochs; validation-selected epoch 8. | Learning dynamics and selected model. |
| `experiment_metadata.json`, `data_quality_summary.json`, `label_mapping.json` in the same directory | V/L: values agree with the relevant saved outputs; metadata is incomplete for independent reproduction. | Split, settings, labels, cleaning summary. |
| Five PNG charts in `research/experiment_results/charts/` | V: all visually inspected; dimensions/DPI checked below. | Available experimental figures. |
| Dataset examples and two error panels embedded in notebook cells 11 and 32 | V/L: inspected after temporary extraction; not available as separate original exported PNGs in the supplied chart folder. | Optional qualitative material, with selection caveats. |
| Both `.pth` files in `backend/models/` | V: owner-supplied full dictionaries read with `weights_only=True`; metadata and tensor shapes inspected; hashes recorded below. | Model identity, class order and preprocessing provenance. |
| `evidence/test_results/notebook_consistency.json`, `FUNCTIONAL_TESTS.md`, browser/backend evidence | V/L: separate application-verification evidence already present. | Prototype reproducibility, not a second test-set experiment or clinical evaluation. |
| `research/journal_template/jichi_official_template.zip` and `official_source/` | V: official-link provenance established; `template.tex`, `jichi.cls`, template README and sample bibliography read. | Formatting source, with unresolved contradictions. |
| `research/dataset_metadata_checked.json` | V/L: current official Kaggle metadata retrieved during this audit; original experiment's downloaded archive is absent. | Current source/version/license corroboration, not proof of the exact training download. |

The local application package `aplikasi/` duplicates working artifacts and is not an independent evidence source.

## 3. Headline metric reconciliation

Full precision below comes from `model_comparison.csv`; saved notebook cell 27 (execution 18) agrees after its four-decimal display rounding. Cell 28 (execution 19), both classification reports, and the plotted confusion matrices agree independently at the aggregate-count level.

| Model / metric | Full-precision recorded value | Percentage, two decimals | Requested figure | Finding |
|---|---:|---:|---:|---|
| CNN accuracy | 0.7102272727272727 | 71.02% | 71.02% | V: agrees. |
| CNN macro-F1 | 0.6980140917937151 | 69.80% | 69.80% | V: agrees. |
| ViT accuracy | 0.8377525252525253 | 83.78% | 83.78% | V: agrees. |
| ViT macro-F1 | 0.8335932555651107 | 83.36% | 83.36% | V: agrees. |

Additional recorded test results:

| Model | Test loss | Macro precision | Macro recall | Training seconds | Selected epoch | Total / trainable parameters |
|---|---:|---:|---:|---:|---:|---:|
| Custom CNN | 0.8984725616797052 | 0.7084400604586133 | 0.7083025229775821 | 170.25869059562683 | 3 | 1,174,244 / 1,174,244 |
| Pretrained ViT | 0.47267827956062375 | 0.8378644902505481 | 0.8365977230713152 | 217.69250011444092 | 8 | 85,801,732 / 3,076 |

**D:** ViT minus CNN is **12.752525 percentage points in accuracy** and **13.557916 percentage points in macro-F1**. Rounded differences are 12.75 and 13.56 percentage points. Do not describe these as relative-percent improvements or statistically significant effects.

### Confusion matrices: transcribed and checked

Rows = dataset labels; columns = predicted labels, both ordered `glioma`, `meningioma`, `notumor`, `pituitary`. These integer counts were transcribed from `charts/confusion_matrix_comparison.png`; there is no machine-readable confusion-matrix export in the supplied folder.

| CNN actual / predicted | Glioma | Meningioma | No tumor | Pituitary | Row support |
|---|---:|---:|---:|---:|---:|
| Glioma | 200 | 99 | 55 | 32 | 386 |
| Meningioma | 48 | 205 | 94 | 51 | 398 |
| No tumor | 8 | 3 | 382 | 7 | 400 |
| Pituitary | 9 | 51 | 2 | 338 | 400 |

| ViT actual / predicted | Glioma | Meningioma | No tumor | Pituitary | Row support |
|---|---:|---:|---:|---:|---:|
| Glioma | 279 | 63 | 33 | 11 | 386 |
| Meningioma | 30 | 286 | 42 | 40 | 398 |
| No tumor | 0 | 1 | 395 | 4 | 400 |
| Pituitary | 10 | 23 | 0 | 367 | 400 |

**D:** totals are 1,584 for each model; diagonal sums are 1,125 and 1,327, leaving 459 and 257 errors. Accuracy, all four class precisions/recalls/F1 scores, and macro means recomputed from these counts agree with CSV values within `1e-12` arithmetic tolerance. This tolerance checks table arithmetic only; it is not an inference-equivalence tolerance or a statistical confidence bound.

| Dataset class | Support | CNN precision / recall / F1 (%) | ViT precision / recall / F1 (%) |
|---|---:|---|---|
| Glioma | 386 | 75.47 / 51.81 / 61.44 | 87.46 / 72.28 / 79.15 |
| Meningioma | 398 | 57.26 / 51.51 / 54.23 | 76.68 / 71.86 / 74.19 |
| No tumor | 400 | 71.67 / 95.50 / 81.89 | 84.04 / 98.75 / 90.80 |
| Pituitary | 400 | 78.97 / 84.50 / 81.64 | 86.97 / 91.75 / 89.29 |

The classification-report CSV's `accuracy` row broadcasts its scalar into every column, including `support`, because of the DataFrame export. That cell is **not a sample count**. Use class supports or the macro/weighted summary support of 1,584.

## 4. Claim-to-evidence matrix

| ID | Candidate statement / issue | Evidence | Status and permitted interpretation |
|---|---|---|---|
| E01 | Dataset source is Nickparvar's Brain Tumor MRI Dataset. | Notebook cells 5–8; official [Kaggle dataset](https://www.kaggle.com/datasets/masoudnickparvar/brain-tumor-mri-dataset) and [metadata API](https://www.kaggle.com/api/v1/datasets/view/masoudnickparvar/brain-tumor-mri-dataset). | V/L: slug corroborated; exact downloaded version/archive hash not saved. |
| E02 | Raw data comprised 5,600 Training and 1,600 Testing images. | Saved cell 8; current Kaggle metadata describes the same totals. | V: report those experiment counts, not an older dataset count from unrelated literature. |
| E03 | Cleaning retained 5,429 Training-pool and 1,584 Testing images. | Cell 8, quality JSON, cell 10, class-distribution plot. | V: 7,013 total retained images; not 7,013 training images. |
| E04 | Zero invalid images and zero cross-split identical hashes were recorded. | Cell 8, quality JSON. | V/L: byte identity only; does not establish absence of patient/source or near-duplicate leakage. |
| E05 | Within-split deduplication removed 171 Training and 16 Testing entries. | Saved cell 8; counts reconcile raw and retained totals. | V: further cleaning occurred despite current source's broad duplicate-removal description. Raw file/hash manifest needed to inspect which images were removed. |
| E06 | Stratified 80:20 train/validation partition with base seed 42. | Cell 13, metadata. | V: 4,343 train, 1,086 validation; 1,584 held-out test images. Image/file-level, not patient-level. |
| E07 | Shared RGB resize and normalization. | Cells 15, 34; checkpoint metadata. | V: RGB → Resize(224,224) → ToTensor → Normalize mean/std `[0.5,0.5,0.5]`. No inference flip; no recorded crop, segmentation, histogram equalization or margin removal. |
| E08 | Training augmentation is horizontal flip only. | Cell 15. | V: probability 0.5. Do not add rotation/zoom/color augmentation to Methods. |
| E09 | CNN was trained from random initialization. | Cells 17 and 21. | V: four exact convolutional blocks, not a pretrained CNN or a novel optimized architecture. |
| E10 | ViT uses pretrained ImageNet-21k representations. | Cell 24, checkpoint model name, [official model card](https://huggingface.co/google/vit-base-patch16-224-in21k). | V/L: frozen encoder and trainable four-class head; no claim that full-backbone fine-tuning was performed. |
| E11 | The two models share task and split. | DataLoader source, metadata and test-label assertion in cell 27. | V/L: pretraining, capacity, weight decay, RNG state and completed epochs differ. This does not isolate the effect of convolution versus self-attention. |
| E12 | AdamW, batch size 16, weighted cross entropy, max 8 epochs, patience 3. | Cells 4, 17, 19, 21, 24. | V: model/head LR `1e-3`; CNN weight decay `1e-4`, ViT `0.01`. Conditional encoder LR `2e-5` was inactive. |
| E13 | Models selected by best validation macro-F1. | Cell 19 and both history CSVs. | V: CNN epoch 3; ViT epoch 8. Test-based selection is not present in shown source, but unseen prior tuning cannot be independently excluded. |
| E14 | CNN completed six epochs, ViT eight. | History CSVs and saved training logs. | V: both had an eight-epoch ceiling; both were not trained for eight completed epochs. |
| E15 | CNN validation deteriorated after its best checkpoint. | CNN history and curve. | V/L: epoch-5 validation loss 1.007653 and macro-F1 0.480632 are an observed instability; cause is not established. Do not assert a proven clinical or architectural explanation. |
| E16 | ViT showed improving recorded validation macro-F1 across eight epochs. | ViT history and curve. | V/L: observational training behavior; no convergence theorem, robustness result, or unseen-epoch prediction. |
| E17 | ViT had higher measured test metrics in this run. | All aggregate/per-class results above. | V/L: descriptive comparison only. No p-value, uncertainty interval or independent repeated-run distribution exists. |
| E18 | Training durations and parameter counts differ. | Comparison CSV, cells 17, 24, 27. | V/L: durations are this run's fitting interval, with six versus eight epochs; exclude upstream pretraining and model download. They are not matched-budget benchmarks or application latency. |
| E19 | Recorded original training environment was GPU-based. | Saved cell 4: Python 3.13.18, PyTorch 2.14.1+cu130, CUDA, Tesla T4. | V/L: report as saved output, not a currently rerun environment. Original CPU/RAM, exact Transformers/torchvision versions and full package lock missing. |
| E20 | App reproduces source inference on two supplied inputs. | `evidence/test_results/notebook_consistency.json`. | V/L: four comparisons on CPU float32/eager attention, maximum observed score difference 0.0. Separate environment: Python 3.13.7, torch 2.10.0+cpu, Transformers 5.2.0. Not a reproduction of full test accuracy. |
| E21 | Original checkpoint metadata is consistent with labels and normalization. | Read-only inspection of both `.pth` dictionaries. | V: CNN 50 state-dict entries; ViT 200; ViT head `(4,768)`, position embedding `(1,197,768)`. |
| E22 | Entire test set was successfully reloaded from backup. | Baseline document asserts this, but supplied notebook has no separate reload-and-full-evaluation cell. | L: retain as a project assertion only; a distinct raw reload log and per-image outputs are missing. |
| E23 | Specificity/AUC, calibrated probabilities or threshold operating points are available. | No matching exports. | M: specificity is derivable one-vs-rest from a verified matrix; AUC requires per-image score vectors/labels. Neither was originally reported in supplied CSVs. Calibration was not evaluated. |
| E24 | Statistical superiority, ablation effects or external validity. | No repeated seeds, ablation datasets/results, external cohort or paired prediction export. | M/P: do not invent results. Journal-readiness gap; possible future studies below. |
| E25 | Application functions correctly as a local research prototype. | Existing 20 backend tests, six browser tests, screenshots and demonstration. | V/L: software-functional evidence only; no usability study, clinician study or clinical validation. |
| E26 | Dataset ethical permission and author declarations can be finalized. | Public dataset record; no author-approved declarations. | M/L: current record lists CC BY 4.0; underlying-source attribution/permissions and institutional ethics justification still need confirmation. Do not invent IRB approval or exemption. |

### Exact configuration to preserve

CNN: each block contains two bias-free 3×3, padding-1 convolutions, each followed by BatchNorm and in-place ReLU, then 2×2 max pooling and Dropout2d. Channel progressions are **3→32→64→128→256**; block dropout is **0.05, 0.10, 0.15, 0.20**. Adaptive average pooling `(1,1)` → flatten → dropout **0.40** → linear **256→4**. All 1,174,244 parameters were trainable.

ViT: **`google/vit-base-patch16-224-in21k`**, 224×224 RGB, 16×16 patches, base-sized encoder (768-dimensional embeddings, 12 blocks, 12 attention heads, intermediate dimension 3,072), four output labels. The 3,076 trainable parameters are the **768×4 + 4 classification head**. `vit_unfreeze_last_n = 0`; optional unfreezing paths in the notebook were not the recorded experiment.

The base seed and split seed are 42. CNN initialization/training resets RNGs to 42; ViT resets RNGs to **43** while its checkpoint's `seed` field still stores the base value 42. The ViT DataLoader generator is reset to 42. The earlier preview batch advances that generator before CNN training; identical loaders do not imply identical batch-order or augmentation draws. Preserve this distinction when describing reproducibility.

Class weights follow `N_train / (4 × n_class)` using training counts, giving approximately **0.969420, 0.979035, 1.059268, 0.997016** in the required class order (D). PyTorch's default weighted mean cross entropy divides the batch's weighted loss sum by the sum of target-class weights, not simply by batch size. Epoch logs then average batch losses weighted by batch sample count; keep a future mathematical description consistent with that implementation.

### Split/class accounting from saved notebook cell 13

| Class | Cleaned Training pool | Train | Validation | Cleaned Test |
|---|---:|---:|---:|---:|
| Glioma | 1,400 | 1,120 | 280 | 386 |
| Meningioma | 1,386 | 1,109 | 277 | 398 |
| No tumor | 1,281 | 1,025 | 256 | 400 |
| Pituitary | 1,362 | 1,089 | 273 | 400 |
| Total | 5,429 | 4,343 | 1,086 | 1,584 |

Current official Kaggle metadata lists version 2, updated **13 February 2026**, with a raw 7,200-image description and CC BY 4.0 license. This corroborates the notebook's raw totals; a historical 7,023-image description must not be substituted. The run did not pin a dataset version or archive checksum, so version 2 is **consistent with**, not conclusively proven to be, the downloaded input. Source-level claims about duplicate removal do not override the notebook's observed additional removals. See `research/dataset_metadata_checked.json` and the primary links in E01.

## 5. Figure audit

All five standalone PNGs report approximately 300 DPI (`299.9994` due to metadata representation), and their raster dimensions are adequate for inspection. There are no supplied vector equivalents.

| File in `research/experiment_results/charts/` | Pixel dimensions | Numerical/visual finding | Preparation needed later |
|---|---:|---|---|
| `distribusi_kelas.png` | 3845×1142 | Represents the cleaned Training pool and cleaned Testing split; not train/validation individually. | English labels; caption must identify the pool correctly. |
| `learning_curve_custom_cnn.png` | 4752×1142 | Six epochs; clear epoch-5 validation deterioration. | English labels; indicate selected epoch 3 without changing values. |
| `learning_curve_pretrained_vit.png` | 4752×1142 | Eight epochs; selected epoch 8. | English labels; retain train/validation distinction. |
| `confusion_matrix_comparison.png` | 4049×1442 | Counts reproduce CSV metrics; separate color scales. | English labels; editable/count export or carefully checked transcription; do not compare color intensity as though the scales were shared. |
| `perbandingan_metrik.png` | 2946×1447 | Both models' four aggregate metrics agree with CSVs. | English labels; avoid duplicating a table without an analytical purpose. |

Notebook cell 11 contains a 4×4 example panel. Cell 32 contains the first eight misclassified test images **per model**, selected by ordered indices, not random sampling. All displayed labels there are glioma; the panels are not representative of the entire error distribution. They cannot establish a clinical mechanism for an error. Standalone example/error images listed in the notebook's output directory are absent from the supplied chart folder, although embedded notebook renderings remain available. Future extraction must preserve this provenance; it is not evidence of newly run experiments.

No figures were translated, redrawn or generated for this first-task audit.

## 6. Official template audit and conflicts

Provenance: [official JICHI submissions page](https://jurnal.unimus.ac.id/index.php/ICHI/about/submissions) → its LaTeX control → [read-only Overleaf project](https://www.overleaf.com/read/xwqmkqvpdthm). Vendor ZIP and extracted files are in `research/journal_template/`; they remain unmodified. ZIP SHA-256: `7570943d9409be5c53a8eb781378ce78066c7cf195ad0b45c7d49858c5c4cec7`.

Static source inspection found:

- The live page specifies Times New Roman; the class loads Libertinus and Helvetica. Its base body is 10pt, author 12pt, abstract/keywords 9.5pt; the page specifies 11pt, 11pt and 10pt respectively. Resolve editorial precedence before final typesetting.
- The template README describes double-column layout, but `template.tex` describes single-column layout and `jichi.cls` loads an article without a two-column option. Preserve actual class behavior rather than silently reconstructing a different template.
- The class uses numeric, sorted/compressed `natbib` with `vancouver`. `vancouver.bst` is not in the ZIP; an installed TeX distribution may supply it. No TeX engine, BibTeX or `kpsewhich` was found on this environment's PATH; compilation is unverified.
- Sample author/affiliation fields, ORCIDs, DOI, journal dates and article history are examples, not this project's metadata. Template bibliography contains an entry with `year={0}`; none of its sample references is accepted as verified manuscript evidence.
- The example preamble suppresses warnings. A future working manuscript should expose compilation diagnostics; retain the pristine vendor copy for comparison. The class header also hard-codes September despite accepting a month argument; leave publication metadata to the editor.

The live page additionally requests statistical comparisons, specificity/AUC and ablation evidence. These are absent from the supplied experiment exports. Its title-significance wording must not be satisfied by adding untested claims such as robustness, clinical accuracy or low latency. Preserve the user's exact neutral title pending a defensible editorial decision. These are readiness gaps, not authorization to run new experiments now.

## 7. Missing evidence and unresolved issues

| Priority | Missing item / inconsistency | Why it matters / action before a final submission |
|---|---|---|
| Critical | Patient identifiers and patient-group split evidence. | Cannot claim patient-independent evaluation; retain limitation even if file hashes do not overlap. |
| High | Dataset archive/version checksum, complete file manifest, train/validation/test membership and per-file hashes. | Needed to independently reconstruct the exact split and cleaning. Counts alone do not prove identical inputs. |
| High | Per-image `y_true`, both models' `y_pred`, four-class scores and stable image IDs. | Required for paired error analysis, ROC-AUC and defensible resampling. Values exist as runtime variables in notebook source but are not exported. |
| High | Repeated independent runs, statistical protocol, uncertainty intervals and ablation outputs. | No significance test or robustness claim can be manufactured from one pair of aggregate scores, four classes or correlated training epochs. |
| High | Exact original software lock, CPU/RAM and run timestamp. | Saved GPU/Python/torch output is available; local app versions are not substitutes for missing training versions. |
| High | Journal typography/layout interpretation and TeX dependencies. | Official sources conflict; compilation and final formatting remain unverified. |
| High | Author names/order, ORCIDs, institutional email, funding/conflicts, contributions and ethics/data statements. | Git identity and assumed absence of funding are not author-approved declarations. IRB exemption cannot be invented. |
| Medium | Public research-data/code availability decision. | Repository is private; do not call it openly available or expose its owner in a blinded manuscript. Reviewer access must be planned. |
| Medium | Source-linked, full-resolution qualitative panels and source-rights attribution. | Embedded images alone do not establish all original file IDs or redistribution permissions. |
| Medium | Original package-reload/full-test proof asserted in baseline. | Two-image CPU consistency does not independently substantiate reloaded full-set accuracy. |
| Medium | Formal notation table, protocol pseudocode and parameterized complexity discussion. | Can be derived from the existing method later; no new architecture, theorem, global convergence guarantee or unmeasured FLOP count should be invented. |

The strongest supported phrasing is that **the pretrained, frozen-encoder ViT configuration obtained higher recorded test metrics than the from-scratch Custom CNN configuration on the same image-level split in this experiment**. Limit explanations to hypotheses unless separately tested.

## 8. Future work boundaries — proposals, not completed results

P: recover the exact dataset/split and export per-image predictions; agree on repeated-run/paired-test methodology; investigate patient/source-group splits where identifiers permit; evaluate an external cohort; study calibration and ROC-AUC; compare frozen versus partially unfrozen ViT and matched pretraining/budget CNN baselines; benchmark runtime under controlled hardware and batch conditions. Each would require a separately documented execution and new evidence before inclusion as a result. No such experiment is performed or authorized by this audit.

## 9. Reproducibility fingerprints

| Artifact | SHA-256 |
|---|---|
| Research notebook | `a910db0770ac2c7086acb9c04f1f0e3a0cf69f78a957d4d3ae66249114093cdb` |
| `model_comparison.csv` and identical duplicate | `8e267167c441fc4f19b204c1164c803094e9dfcd52c6d4abf5c9ed2163d9699b` |
| CNN classification report | `c0ca9d4b44bb6ce994c8305173d80a18e6ead68c0b39793b0d9c5717dcee5417` |
| ViT classification report | `19807580b0797601d15d28f430bb3576c1350991fb3c653a02cffca18264de52` |
| CNN training history | `598719eb7c68446d7e7b9089c13c48bd931887b976137668f95717473a893dcb` |
| ViT training history | `c6f4a1ffb2cfb95c58c61dfb7264c01e9bd8f926cef9bfc636037e01d5383f6f` |
| CNN complete checkpoint, 4,723,941 bytes | `8812f5d55f8ba16be4722e59d0e9afca108760da13e28e98869887c158670b6f` |
| ViT complete checkpoint, 343,291,421 bytes | `bd7e08a426e9a610657067475f9d9e08a7a9908b96e9b88b3c974f8f091665b5` |

Related documents: [article outline](ARTICLE_OUTLINE.md) and [references audit](REFERENCES_AUDIT.md).
