# Draft status — Introduction, Preliminaries and Methodology

Updated **30 December 2026, Asia/Jakarta**. This task creates a partial editable manuscript, not a submission-ready article or final PDF.

## Completed files

| File | Content / state |
|---|---|
| [main.tex](main.tex) | Working entry point using the official `jichi` class and numbered Sections 1–3. A plain draft front-matter block avoids showing sample author names, DOI, issue/history metadata or declarations. |
| [01_introduction.tex](sections/01_introduction.tex) | Academic American English introduction, critical protocol comparisons, explicit research questions, bounded contributions and principal recorded findings. |
| [02_preliminaries.tex](sections/02_preliminaries.tex) | Notation table; softmax/prediction, convolution, token sequence, attention, weighted loss, frozen-encoder constraint and class/macro metric formulations. |
| [03_methodology.tex](sections/03_methodology.tex) | Recorded dataset/split, exact architectures, transforms, optimization, stopping, seeds, environment, evaluation limits, pseudocode and symbolic computational costs. |
| [experimental_workflow.tex](Figures/experimental_workflow.tex) | Editable TikZ vector figure embedded by Methodology. Test data bypass training and checkpoint selection; validation has no parameter updates. |
| [experimental_workflow.svg](Figures/experimental_workflow.svg) | Editable standalone vector review copy of the same protocol; rendered and visually checked in headless Chrome. |
| [references.bib](references.bib) | 23 actually cited entries: 19 scholarly references and four technical/data sources. No unused padding entries. |
| [CITATION_TRACEABILITY.md](CITATION_TRACEABILITY.md) | Source-access levels, original section/equation locations, allowed claims, restrictions, and I/P/M paragraph mappings. |
| [BUILD_CHECKS.json](BUILD_CHECKS.json) | Machine-readable static-validation and word-count results; explicitly records absence of compilation. |
| [README.md](README.md) | Local build instructions, provenance and template/DOI-display notes. |

The requested title is preserved. Abstract, Results and Discussion, Conclusion and Future Works, author metadata and declarations have not been drafted or invented as part of this task.

## Word budgets and actual counts

Counts use the original CTAN TeXcount script through the existing Git Perl executable. The script ran successfully; it does not require a TeX engine. “Text” below is TeXcount's `Words in text` counter using its default parser, not a hand-adjusted estimate. Headers and detected captions are reported separately; mathematical symbols and float bodies are not counted as ordinary prose by this tool. Final journal counting rules may differ.

| Section | Approved planning budget | Text | Headers | Detected captions / outside text |
|---|---:|---:|---:|---:|
| Introduction | 1,250; required range 1,000–1,500 | **1,248** | 1 | 0 |
| Preliminaries | 650 | **650** | 17 | 7 |
| Methodology | 1,300 | **1,295** | 30 | 73 |
| Total for this partial draft | 3,200 planned | **3,193** | 48 | 80 |

The approximately 5,775-word full-article plan remains a future target, not a claim about completed text. Word-count tool source: [CTAN TeXcount](https://ctan.org/pkg/texcount); downloaded `texcount.pl` SHA-256 `563049292e565808e78df75703a966c0064b9a956cb07edb65236eee0007fb90`. The tool was kept in temporary storage, not added as an application dependency.

## Evidence preserved

- Source raw counts: Training 5,600; Testing 1,600. After recorded cleaning: Training pool 5,429; held-out test 1,584. Image-level stratification: training 4,343 and validation 1,086.
- Class order remains `glioma`, `meningioma`, `notumor`, `pituitary`. No claim of patient-independent partitioning is made.
- CNN: four exact two-convolution blocks, channels 32/64/128/256; bias-free 3×3 convolutions with normalization/ReLU, pooling and block dropout 0.05/0.10/0.15/0.20; adaptive pooling; dropout 0.40; linear 256→4; 1,174,244 trainable parameters.
- ViT: `google/vit-base-patch16-224-in21k`, 224-pixel input, 16-pixel patches, 12 blocks/heads, embedding 768 and intermediate width 3,072; **encoder frozen, only the 3,076-parameter head updated**, 85,801,732 total parameters. Optional unfreezing was inactive.
- Weighted cross entropy uses the documented sum-of-target-class-weights denominator. AdamW learning rate and weight decay remain model-specific, with no invented optimizer settings or convergence claim.
- The split/base seed 42 and the ViT initialization reset 43 are distinguished. Six completed CNN epochs versus eight ViT epochs and their validation-selected checkpoints are preserved.
- Original GPU training output and later CPU prototype verification are reported as separate environments and scopes.
- Nine audited source hashes were checked: notebook, six experiment CSVs and both checkpoints. All match the prior evidence matrix; none was modified. No training, new statistical test, calibration or additional model inference was performed in this drafting task.

## Original-source verification and corrections

The 19 scholarly citations comprise 18 sources with relevant original full-text sections inspected and one original abstract-only source, Hossain et al. Its use is restricted to the model families and explainability methods stated in that abstract. It is not cited for undocumented training, patient grouping or numerical results.

Two earlier reference-audit descriptions were narrowed after full-text checking:

1. Asiri et al.'s “fine-tuned” title does not prove that all backbone parameters were updated. Introduction describes adapted pretrained configurations and explicitly avoids inferring encoder-wide training from terminology alone.
2. Rustom et al. compare an ImageNet-initialized AlexNet baseline with additional camouflage-animal transfer, not a pure randomly initialized baseline. Their different glioma-subtype labels are treated as protocol diversity rather than a matched comparison.

The actual project settings and metrics are supported by local artifacts, not assigned to an external paper. No literature accuracy figures, unmeasured clinical effect, statistical significance, invented DOI, or author declaration has been imported.

The partial cited list is **not yet a final 25–40-reference bibliography**. Thirteen of the 19 scholarly papers fall in the provisional 2022–2026 window. Including all four technical/data entries changes the denominator; counting the dated 2026 dataset gives 14/23 (60.9%), while undated documentation is not assumed recent. The full-article reference-count and 70% recency requirements therefore remain pending. Further references must support relevant later claims, not serve as quota padding. The journal's five-to-seven-year wording remains an editorial ambiguity.

## Template and bibliography handling

The working `jichi.cls` is byte-identical to the official downloaded class. Its Libertinus/Helvetica packages, 10pt base and other supplied behavior are retained. Conflicts with the live journal typography rules and the template README's column description remain documented in [the evidence matrix](../../docs/ARTICLE_EVIDENCE_MATRIX.md); no final-format compliance is claimed.

The unchanged CTAN `vancouver.bst` is bundled to resolve the previously missing bibliography-style file. Source: [CTAN Vancouver](https://ctan.org/pkg/vancouver); author Folkert van der Beek; LPPL 1.3 license retained in its header. SHA-256: `3e335079b35c68d610985398b5efc10f1ab32c0d2fb7a7cab9b9506d66c46130`.

That style reads a DOI field but sets `adddoiresolver` to zero by default. All 14 verified journal DOIs are retained in `doi` fields and mirrored in `note` fields, whose output is supported by the standard style. Redundant journal DOI-resolver URL fields were removed. This is a display-compatible bibliography choice, not a change to reference identity or to the official class/style. Numeric citation ordering is assigned during a later BibTeX build; no citation numbers were invented or manually fixed.

The draft does not suppress compilation warnings. Its plain page style intentionally prevents demonstration journal publication metadata and copyright defaults from being printed. This temporary draft front matter is not a finalized journal title page or an author-approved anonymity decision.

## Build status and checks

**Compilation status: not attempted because no LaTeX engine is available in the checked environment.**

`pdflatex`, `xelatex`, `lualatex`, `bibtex`, `latexmk` and `tectonic` were not found on PATH. Additional checked locations were the user/system MiKTeX `miktex/bin/x64` directories and TeX Live 2025/2026 Windows binary directories; no engine was found there. No TeX installation or remote compiler was added.

Consequently, there is no draft compile log, no observed TeX compilation-error list, and no manuscript PDF. This is **not** a claim of a successful or error-free compilation. In particular, package availability, rendered TikZ spacing, float placement, bibliography typography, line/page overflow and cross-reference resolution after BibTeX remain to be checked in an actual TeX build.

Completed static checks:

- All 23 citation keys resolve; no duplicate or unused bibliography keys.
- All 19 section/equation/table/figure/algorithm labels are unique, and referenced labels resolve in the source.
- Included section/figure files exist; braces and document environments balance.
- Bibliographic publication years and DOI-display notes are present for the 14 journal entries; personal names and accent encodings were reviewed against the source metadata/text.
- The copied class and downloaded bibliography style match their pristine source/hash.
- The SVG parses and its independent review rendering was visually inspected. It is a protocol diagram, not a replacement for experimental charts.
- TeXcount succeeded for all three section files; source artifacts remain unchanged.

See [README.md](README.md) for the later `pdflatex` → `bibtex` → `pdflatex` → `pdflatex` draft build sequence. Any resulting `main.pdf` remains a draft and must not be labeled the final JICHI article.

## Remaining work before final manuscript preparation

- Draft and verify Abstract/Keywords, Results and Discussion, Conclusion and Future Works only when requested.
- Obtain human-approved authorship, funding, conflicts, contributions, ethics justification and data/code availability statements. The code/model repository remains private; do not call it openly available or expose identifying metadata in a blinded version.
- Resolve the exact dataset archive/split provenance and original environment gaps, or retain the limitations honestly.
- Recover per-image outputs for any future AUC/paired analysis; no such results exist in the current exports. Repeated-run, external-validation and ablation requests require separately executed and documented work.
- Resolve journal typography/title-format interpretation, select only claim-relevant references and recompute the complete bibliography's recency ratio.
- Compile, inspect, revise and review the working draft before any final PDF or submission.

No commit, GitHub push, journal submission or final PDF has been made in this drafting task.
