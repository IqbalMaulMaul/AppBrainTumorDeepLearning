# Article outline — evidence-led plan, not a manuscript

Date: **30 December 2026, Asia/Jakarta**. Scope: first-task planning only. No final title page, abstract prose, manuscript paragraphs, final bibliography, or LaTeX manuscript has been drafted.

## 1. Title, scope and central argument

Use the requested title unchanged:

**Comparative Evaluation of Custom Convolutional Neural Network and Pretrained Vision Transformer for Brain Tumor MRI Classification.**

Research question: how do the recorded from-scratch Custom CNN and frozen-encoder pretrained ViT configurations compare on the same four-class, image-level MRI split, considering aggregate/class-level performance and the recorded training context?

Position the work as a **bounded comparative experiment with a local demonstration**, not a new architecture, clinical diagnostic system, or definitive comparison of the CNN and transformer model families. ImageNet pretraining, different parameter counts, seeds, weight decay and completed epochs are part of the experimental comparison, not controlled-away factors.

The journal requests an explicit significance attribute in a title. The present neutral title is evidence-respecting; do not add “robust,” “clinically validated,” “efficient,” “significant” or similar claims merely to match that preference. Record the editorial issue rather than changing the user's title without justification. See [evidence matrix](ARTICLE_EVIDENCE_MATRIX.md).

## 2. Word budget

These are planning targets within the user's requested ranges, not a claim that text already exists. References are excluded from the following narrative budget; confirm the journal's counting treatment of captions, tables and declarations before the final count.

| Component | Planned words | Constraint / purpose |
|---|---:|---|
| Abstract | 225 | Required 200–250; one paragraph. |
| Introduction | 1,250 | Required 1,000–1,500. |
| Preliminaries | 650 | Only theory/notation used by the actual method. |
| Methodology | 1,300 | Exact source configuration and split protocol. |
| Results and Discussion | 1,750 | Supported results, interpretation and limitations. |
| Conclusion and Future Works | 400 | Required 300–500. |
| Declarations | 200 | Author-confirmed statements only. |
| **Planned narrative total** | **5,775** | Within 4,000–8,000. |

Use academic **American English**. A final independent count must enforce all subsection limits; shortening the Results to meet a page target must not remove limitations.

## 3. Front matter: title, abstract and keywords

### Title and author metadata

- Preserve the supplied title and the identity of both actual model configurations.
- Collect author-approved names/order, ORCIDs, institution/city/country, institutional emails and corresponding author. Never infer publication authorship from GitHub/Git configuration.
- Plan a blinded review version and separate author metadata according to journal instructions. Remove identifying PDF properties and repository-owner references from the blinded version.
- Publication DOI, volume/issue/pages and acceptance/history dates are editor-managed; the vendor template's examples are not article metadata.

### Abstract content allocation — no abstract prose yet

| Part | Approximate words | Evidence / limit |
|---|---:|---|
| Context | 30 | Literature-backed image-classification research context; avoid unsupported prevalence or diagnostic claims. |
| Problem | 35 | Need for a transparent comparison of scratch CNN versus pretrained frozen ViT under the recorded protocol; no assertion of a novel unsearched literature gap. |
| Method | 65 | Four classes, cleaned counts/split, exact models, shared preprocessing, weighted loss and validation-based selection. |
| Results | 65 | CNN 71.02% accuracy/69.80% macro-F1; ViT 83.78%/83.36%; one run per configuration, image-level test set. |
| Implication/limit | 30 | Descriptive advantage in this experiment, with patient-group/external/statistical validation still absent. |

Total target 225 words. Define abbreviations at first use; no citations, p-values, AUC, calibration results or clinical implications unsupported by the experiment.

Proposed keywords for later review: **brain tumor classification; magnetic resonance imaging; convolutional neural network; vision transformer; transfer learning**.

## 4. Section 1 — Introduction, 1,250 words

| Subtopic | Words | Argument to develop later | Evidence needed |
|---|---:|---|---|
| MRI image-classification research context | 225 | Define the four-label research task and distinguish dataset labels from clinical diagnosis. | Recent verified MRI/medical-imaging literature; no invented clinical statistics. |
| CNN representation learning and scratch training | 225 | Explain why a compact CNN is a meaningful baseline, with limitations dependent on training/data. | Foundational CNN and recent MRI classification studies. |
| Pretrained ViT and frozen-backbone transfer | 250 | Distinguish head-only adaptation from whole-model fine-tuning; motivate transfer under limited labeled data. | Verified ViT/pretraining/medical-transformer sources. |
| Critical comparison of related studies | 300 | Compare protocols, split units, pretraining and metrics rather than ranking reported percentages across incompatible datasets. | Recent primary studies, plus reporting/leakage guidance. |
| Research question, bounded contributions and roadmap | 250 | State what this experiment actually contributes, what it does not test, and how the paper is organized. | Local protocol/results and the audited reference pool. |

Candidate contributions, subject to literature review rather than novelty claims:

1. A traceable comparison of two specified configurations with common class mapping, split and evaluation transform.
2. Aggregate and class-level error reporting with validation-selected checkpoints and an explicit parameter/timing context.
3. A local prototype demonstrating actual checkpoint inference, accompanied by a candid reproducibility and validity boundary.

Avoid claiming the first CNN–ViT comparison, a new network, a new loss, reduced clinical workload, improved patient outcomes, state-of-the-art accuracy or leakage-free evaluation. The evidence does not establish these.

## 5. Section 2 — Preliminaries, 650 words

### 2.1. Four-class image classification and evaluation notation

Plan a notation table covering the dataset, split sets, image, class label, class count, class weights, parameter sets, logits, softmax scores and confusion matrix. Define macro precision/recall/F1 and accuracy. Use the labels and ordering preserved by the checkpoint.

### 2.2. Convolutional representations for the specified baseline

Explain convolution, normalization, activation, pooling and dropout only to the depth needed to understand the actual four-block architecture. Do not turn this into an unrelated general AI tutorial or claim architectural novelty.

### 2.3. Patch representations and frozen-encoder transfer

Explain 16×16 patch tokens, position embeddings, transformer representations and the four-class linear head. Distinguish encoder parameters from trainable head parameters. A general discussion of self-attention does not prove that it caused the observed performance difference.

### 2.4. Weighted learning objective and score interpretation

Describe the default PyTorch weighted-mean cross entropy accurately: within-batch normalization uses the sum of target-class weights. Explain that softmax outputs are model scores, not calibrated clinical probabilities. Equations should be numbered and actually used in Methodology.

Do not insert invented theorems, convergence guarantees or a “proposed” novel loss. An explanatory complexity formulation can be derived later, with explicit variables and assumptions, without claiming measured FLOPs or latency.

## 6. Section 3 — Methodology, 1,300 words

### 3.1. Dataset provenance and image-level split

- Identify the Kaggle slug; cite the dataset record separately from scholarly literature.
- State current version-2 metadata is consistent with raw 7,200 images, while the experiment archive/version checksum was not preserved.
- Explain recorded invalid-image checks, within-split SHA-256 deduplication and cross-split identity check. These are not patient-level or perceptual deduplication.
- Report retained counts and class distributions: 5,429 Training-pool images split into 4,343/1,086, plus 1,584 test images.
- Explicitly acknowledge absent patient identifiers, unknown acquisition/label verification details and no external cohort.

### 3.2. Shared preprocessing and training augmentation

RGB, resize to 224×224, tensor conversion and checkpoint mean/std `[0.5,0.5,0.5]`. Training adds horizontal flip with probability 0.5; validation/test do not. Do not import additional preprocessing recommended on the dataset page but absent from the notebook.

### 3.3. Exact Custom CNN

Describe four two-convolution blocks: channels 32/64/128/256, bias-free 3×3 kernels, BatchNorm/ReLU, pooling and dropout 0.05/0.10/0.15/0.20; adaptive pooling; dropout 0.40; linear 256→4. Preserve the 1,174,244 trainable parameter count.

### 3.4. Pretrained ViT with frozen encoder

Use `google/vit-base-patch16-224-in21k`; state `vit_unfreeze_last_n = 0`. Specify 85,801,732 total versus 3,076 trainable parameters and a four-class head. Optional unfreezing code is not an executed ablation. Record base seed 42 and ViT initialization/training reset 43.

### 3.5. Optimization, stopping and environment

AdamW, batch size 16, LR `1e-3`, weighted cross entropy, maximum eight epochs, validation macro-F1 selection, patience three. Weight decay differs: CNN `1e-4`, ViT `0.01`. Explain six completed CNN epochs versus eight ViT epochs. Original saved environment: Tesla T4, CUDA, Python 3.13.18, PyTorch 2.14.1+cu130; do not substitute local prototype versions. List missing original environment fields transparently.

### 3.6. Evaluation protocol and prototype boundary

Define the common held-out image-level test evaluation and the four recorded aggregate metrics, class reports and confusion matrix. Describe the local app only as a supplementary demonstration. Separate its two-image CPU consistency result from the original GPU experiment and full test-set performance.

Planned protocol pseudocode should cover indexing → checks/cleaning → stratified split → training-only class weights → shared transform definitions → model-specific training → validation checkpoint selection → test evaluation. The actual source can support that pseudocode without a new experiment. An architecture/data-flow diagram remains to be prepared later.

## 7. Section 4 — Results and Discussion, 1,750 words

### 4.1. Data accounting and scope

Present cleaned class/split counts, and clarify why the test sample total is 1,584. Explain why prior papers describing different dataset versions/splits are not directly comparable experimental baselines.

### 4.2. Aggregate test metrics

Report full-precision-derived rounding from the main CSV and its agreement with saved notebook outputs. Use differences of **12.75 accuracy percentage points** and **13.56 macro-F1 percentage points** only as descriptive arithmetic. Duplicate CSV exports are not repeated runs.

### 4.3. Class-level behavior and confusion patterns

Discuss lower glioma/meningioma recalls than no-tumor recall, with actual class supports and counts. Distinguish dataset-label sensitivity from clinical sensitivity. The matrix may support later one-vs-rest specificity calculations, but no specificity result was originally exported. AUC cannot be reconstructed from aggregate class labels alone.

### 4.4. Learning dynamics and validation selection

CNN best validation macro-F1 0.802371 at epoch 3; epoch-5 instability followed by early stopping at 6. ViT best validation macro-F1 0.882097 at epoch 8. Training metrics are collected during updates with augmentation/training mode; validation uses evaluation mode, so their curves are not identical-condition estimates.

### 4.5. Parameters, timing and pretraining context

Explain the large frozen ViT representation and tiny trainable head versus the fully trained compact CNN. Timing covers different completed-epoch counts and excludes upstream pretraining/download. No controlled computational-efficiency or inference-speed advantage is established. Avoid interpreting fewer trainable parameters as lower total memory or inference cost.

### 4.6. Relationship to prior work and threats to validity

Connect observed patterns to literature as plausible interpretations, not demonstrated causal mechanisms. Compare study designs rather than copying unmatched accuracy values into a leader board. Discuss image-level leakage risk, absent external validation, one configuration/run, different pretraining and optimizer regularization, missing original environment/split manifest, calibration and uncertainty gaps.

The live journal's additional AUC/statistical/ablation requests are currently unmet. Do not run a significance test on four class metrics, two model averages, or correlated epoch logs. Propose a defensible additional protocol separately if requested; keep current results unchanged.

### 4.7. Optional prototype verification

Briefly report real local inference and existing functional tests if space permits. Describe score equality only for the two supplied images under the documented CPU environment. Do not infer diagnostic accuracy, robustness, model calibration or broad hardware equivalence from app tests.

## 8. Planned tables and figures

| ID | Planned item | Existing evidence | Decision |
|---|---|---|---|
| Table 1 | Dataset/class/split accounting | Notebook cells 8, 10, 13; quality JSON. | Prepare editable text later. |
| Table 2 | Exact CNN/ViT training configurations and parameter counts | Source cells 17/19/21/24; checkpoint metadata. | Include pretraining/freeze/seed differences explicitly. |
| Table 3 | Main test metrics | `model_comparison.csv`. | Primary results table; no uncertainty columns invented. |
| Table 4 | Per-class precision/recall/F1/support | Two classification-report CSVs. | Keep support separate from scalar accuracy row. |
| Figure 1 | Actual protocol / architecture data flow | Notebook source. | Not yet drawn; future explanatory figure, not an experiment. |
| Figure 2 | Cleaned class distribution, if needed | `distribusi_kelas.png`. | Translate labels later; identify Training pool correctly. |
| Figure 3 | CNN and ViT learning curves | Two supplied curve PNGs/CSVs. | English redraw later from unchanged values; mark selected epochs. |
| Figure 4 | Test confusion matrices | Existing plotted integer counts. | English labels; preserve class order and explain separate scales. |
| Optional | Metric bar chart or error examples | `perbandingan_metrik.png`; notebook cell 32. | Avoid redundant chart; first-eight-errors panel is selected, not representative. |

Existing PNGs are approximately 300 DPI. Future translation/redrawing should preserve data and provenance; vector export is a presentation task, not a new measured result. Template sample `Figures/figure.png` is not a project result.

## 9. Section 5 — Conclusion and Future Works, 400 words

Plan five short components, without drafting them now:

1. Restate the bounded comparative objective: approximately 50 words.
2. Summarize the verified aggregate/class-level findings: approximately 110 words.
3. Explain the limited research/prototype implication: approximately 60 words.
4. State limitations explicitly: approximately 100 words.
5. Propose concrete future evaluations: approximately 80 words.

Future work may include recovery of split manifests and per-image outputs, patient/source-group validation, independent repeated runs, external data, calibration, ROC-AUC, separately labeled unfreezing/budget ablations and controlled runtime benchmarks. None is a completed experiment. Do not introduce new results in the conclusion.

## 10. Declarations — facts to collect, not statements to assume

| Item | Current status | Required action |
|---|---|---|
| Author contributions | Not confirmed. | Obtain human-approved CRediT roles; AI is not an author. |
| Funding | Unknown. | Confirm support or absence of external funding; do not auto-fill a no-funding declaration. |
| Data availability | Public source identified; exact split manifest absent; code/model repo private. | Define attainable data/code/model access and original-source attribution. Do not label private files openly available. |
| Ethics/IRB | No decision letter or institutional determination supplied. | Confirm the appropriate justification for reuse of public deidentified images; do not manufacture approval/exemption. |
| Conflicts of interest | Unknown. | Obtain explicit author confirmation. |
| Acknowledgments and generative-AI disclosure | AI-assisted software/research-writing work occurred in this project. | Accurately disclose roles and human verification; anonymize review copy as required. |
| Author identity and review metadata | Not supplied as publication-ready information. | Collect and separate identity-bearing metadata from the blind-review manuscript. |

## 11. Reference and LaTeX plan

Use [REFERENCES_AUDIT.md](REFERENCES_AUDIT.md) as a candidate/verification ledger, not a bibliography that has already been cited in prose. Aim for 30–35 relevant references within the requested 25–40, recalculate the recent-reference share after adding dataset and technical documentation entries, and avoid citation padding.

The official wording permits an ambiguous five-to-seven-year window. For planning, use the conservative **2022–2026 inclusive** five-calendar-year scenario and also display a **2020–2026** seven-year scenario; neither is an editorial ruling. Recheck the boundary at actual submission. A 30-entry final list requires at least **21** recent entries; 35 requires **25**; 40 requires **28**.

For later LaTeX development, start a separate working manuscript from the pristine official template, keep the vendor class unchanged until typography/layout precedence is resolved, use numeric Vancouver citations and add only verified bibliography metadata. Inspect dependencies and compilation diagnostics; do not copy example author records, publication metadata or unverified template bibliography entries. No final `.tex`, `.bib` or manuscript PDF is created in this phase.

## 12. Readiness decision

The supplied data are sufficient to plan and substantiate a cautious descriptive comparison, and the four requested headline metrics are verified. Final journal-compliance claims remain premature: split provenance, patient independence, per-image prediction evidence, statistical/ablation/AUC requirements, author declarations, and template conflicts are unresolved. Address these through documented recovery, explicit limitations, editorial clarification or separately approved future work—not invented results.
